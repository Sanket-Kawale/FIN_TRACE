"""
FIN_TRACE · AML SAR Generator Dashboard
Integrated Version: Aesthetic UI + Dual Mode Logic + Database Backend
"""

import streamlit as st
import pandas as pd
import requests
from datetime import datetime
from audit_viewer import show_audit_panel

# ─────────────────────────────────────────────
#  CONFIGURATION
# ─────────────────────────────────────────────
BACKEND_BASE = "http://127.0.0.1:8000"
BACKEND_GENERATE = f"{BACKEND_BASE}/generate"

st.set_page_config(
    page_title="FIN_TRACE · SAR Generator",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  AESTHETIC ENGINE (Custom CSS)
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@300;400;500;600;700&family=Playfair+Display:wght@700&display=swap');

:root {
  --navy:       #0A0F1E;
  --navy-mid:   #0F1729;
  --navy-card:  #131E33;
  --teal:       #2ECAD0;
  --teal-dim:   #1A8F94;
  --amber:      #F5A623;
  --rose:       #E8526A;
  --slate:      #A8B8CC;
  --slate-dim:  #5E7490;
  --white:      #EDF2F7;
  --border:     rgba(46,202,208,0.15);
}

html, body, [class*="css"] {
  font-family: 'IBM Plex Sans', sans-serif;
  background-color: var(--navy) !important;
  color: var(--white) !important;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 2.5rem 3rem !important; max-width: 1400px !important; }

/* SCROLLBAR */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--navy-mid); }
::-webkit-scrollbar-thumb { background: var(--teal-dim); border-radius: 3px; }

/* SIDEBAR */
[data-testid="stSidebar"] {
  background: var(--navy-mid) !important;
  border-right: 1px solid var(--border) !important;
}
.sidebar-logo {
  display: flex; align-items: center; gap: 10px;
  margin-bottom: 2rem; padding-bottom: 1.25rem;
  border-bottom: 1px solid var(--border);
}
.sidebar-logo-text  { font-family:'Playfair Display',serif; font-size:1.15rem; color:var(--white); }
.sidebar-logo-sub   { font-family:'IBM Plex Mono',monospace; font-size:0.62rem; color:var(--teal);
                       letter-spacing:0.12em; text-transform:uppercase; }
.sidebar-section-label {
  font-family:'IBM Plex Mono',monospace; font-size:0.62rem;
  letter-spacing:0.18em; text-transform:uppercase;
  color:var(--teal); margin:1.5rem 0 0.5rem 0;
}

/* INPUTS */
[data-testid="stSelectbox"] > div > div, [data-testid="stRadio"] > div {
  background: var(--navy-card) !important;
  border: 1px solid var(--border) !important;
  color: var(--white) !important;
  border-radius: 6px !important;
  font-family: 'IBM Plex Mono', monospace !important;
  font-size: 0.85rem !important;
}

/* HEADER */
.top-header {
  display:flex; align-items:flex-end; justify-content:space-between;
  margin-bottom:2rem; padding-bottom:1.2rem; border-bottom:1px solid var(--border);
}
.top-header h1 {
  font-family:'Playfair Display',serif; font-size:1.9rem; font-weight:700;
  color:var(--white); margin:0;
}
.top-header p { font-size:0.82rem; color:var(--slate); margin:0.25rem 0 0 0; font-weight:300; }
.badge-row { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.badge {
  font-family:'IBM Plex Mono',monospace; font-size:0.65rem;
  letter-spacing:0.1em; padding:3px 10px; border-radius:20px;
  text-transform:uppercase; font-weight:500;
}
.badge-teal  { background:rgba(46,202,208,0.12); color:var(--teal); border:1px solid rgba(46,202,208,0.3); }
.badge-amber { background:rgba(245,166,35,0.12); color:var(--amber); border:1px solid rgba(245,166,35,0.3); }
.badge-rose  { background:rgba(232,82,106,0.12); color:var(--rose); border:1px solid rgba(232,82,106,0.3); }

/* METRICS */
.metric-card {
  background:var(--navy-card); border:1px solid var(--border);
  border-radius:10px; padding:1.1rem 1.3rem;
  position:relative; overflow:hidden;
}
.metric-card::before {
  content:''; position:absolute; top:0; left:0; right:0; height:2px;
  background:linear-gradient(90deg, var(--teal), transparent);
}
.metric-card.amber::before { background:linear-gradient(90deg, var(--amber), transparent); }
.metric-card.rose::before  { background:linear-gradient(90deg, var(--rose), transparent); }
.metric-label {
  font-family:'IBM Plex Mono',monospace; font-size:0.6rem;
  letter-spacing:0.18em; text-transform:uppercase;
  color:var(--slate-dim); margin-bottom:0.45rem;
}
.metric-value { font-size:1.55rem; font-weight:700; color:var(--white); line-height:1.1; }
.metric-value.teal  { color:var(--teal); }
.metric-value.amber { color:var(--amber); }
.metric-value.rose  { color:var(--rose); }

/* SECTION HEADERS */
.section-header { display:flex; align-items:center; gap:10px; margin:2rem 0 1rem 0; }
.section-header-line { flex:1; height:1px; background:linear-gradient(90deg, var(--border), transparent); }
.section-header-text {
  font-family:'IBM Plex Mono',monospace; font-size:0.65rem;
  letter-spacing:0.2em; text-transform:uppercase; color:var(--teal); white-space:nowrap;
}

/* PROFILE CARD */
.profile-card {
  background:var(--navy-card); border:1px solid var(--border);
  border-radius:10px; padding:1.5rem; height:100%;
}
.profile-avatar {
  width:52px; height:52px; border-radius:50%;
  background:linear-gradient(135deg, var(--teal-dim), var(--navy));
  display:flex; align-items:center; justify-content:center;
  font-size:1.3rem; font-weight:700; color:var(--teal);
  border:2px solid rgba(46,202,208,0.3); margin-bottom:1rem;
  font-family:'IBM Plex Sans',sans-serif;
}
.profile-row {
  display:flex; justify-content:space-between; align-items:center;
  padding:0.6rem 0; border-bottom:1px solid rgba(46,202,208,0.06);
}
.profile-row:last-child { border-bottom:none; }
.profile-row-label {
  font-family:'IBM Plex Mono',monospace; font-size:0.65rem;
  letter-spacing:0.12em; text-transform:uppercase; color:var(--slate-dim);
}
.profile-row-value { font-size:0.82rem; font-weight:500; color:var(--white); }

/* TABLES */
[data-testid="stDataFrame"] {
  border:1px solid var(--border) !important;
  border-radius:10px !important; overflow:hidden !important;
}
[data-testid="stDataFrame"] thead tr th {
  background:rgba(46,202,208,0.07) !important; color:var(--teal) !important;
  font-size:0.6rem !important; letter-spacing:0.12em !important;
  text-transform:uppercase !important; border-bottom:1px solid var(--border) !important;
}

/* NARRATIVE */
.narrative-container {
  background:var(--navy-card); border:1px solid var(--border);
  border-radius:10px; padding:1.8rem 2rem; margin-top:0.5rem;
}
.narrative-text { font-size:0.87rem; line-height:1.8; color:var(--slate); }
.narrative-hint { font-size:0.75rem; color:var(--slate-dim); font-style:italic; margin-top:0.6rem; }

/* BUTTONS */
[data-testid="stButton"] > button {
  background:linear-gradient(135deg, var(--teal-dim), #0F6B70) !important;
  color:var(--white) !important; border:none !important; border-radius:6px !important;
  font-family:'IBM Plex Mono',monospace !important; font-size:0.75rem !important;
  letter-spacing:0.1em !important; text-transform:uppercase !important;
  padding:0.55rem 1.8rem !important; font-weight:500 !important;
  box-shadow:0 4px 15px rgba(46,202,208,0.2) !important;
  transition: all 0.2s !important;
}
[data-testid="stButton"] > button:hover {
  transform:translateY(-1px) !important;
  box-shadow:0 6px 20px rgba(46,202,208,0.35) !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  DATA LOGIC
# ─────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def fetch_metadata():
    try:
        alerts = pd.DataFrame(requests.get(f"{BACKEND_BASE}/alerts").json())
        customers = pd.DataFrame(requests.get(f"{BACKEND_BASE}/customers").json())
        return alerts, customers
    except:
        return pd.DataFrame(), pd.DataFrame()

@st.cache_data(show_spinner=False)
def fetch_transactions(customer_id):
    try:
        data = requests.get(f"{BACKEND_BASE}/transactions/{customer_id}").json()
        df = pd.DataFrame(data)
        if not df.empty and "date" in df.columns:
            df["date"] = pd.to_datetime(df["date"], errors="coerce")
        return df
    except:
        return pd.DataFrame()

# ─────────────────────────────────────────────
#  UI HELPERS
# ─────────────────────────────────────────────
def section_header(text: str):
    st.markdown(f"""
    <div class="section-header">
      <span class="section-header-text">{text}</span>
      <div class="section-header-line"></div>
    </div>""", unsafe_allow_html=True)

def metric_card(label, value, sub="", val_cls="", card_cls=""):
    st.markdown(f"""
    <div class="metric-card {card_cls}">
      <div class="metric-label">{label}</div>
      <div class="metric-value {val_cls}">{value}</div>
      {"<div class='metric-sub'>" + sub + "</div>" if sub else ""}
    </div>""", unsafe_allow_html=True)

def risk_pill(rating: str) -> str:
    color = "Low" # Default
    if rating == "High": color = "High"
    elif rating == "Medium": color = "Medium"
    
    # Map to CSS classes defined above
    return f'<span style="font-family:IBM Plex Mono; font-size:0.65rem; padding:3px 10px; border-radius:20px; text-transform:uppercase; font-weight:600; background:rgba(46,202,208,0.12); color:#2ECAD0; border:1px solid rgba(46,202,208,0.3);">{rating}</span>'

# ─────────────────────────────────────────────
#  INITIALIZATION
# ─────────────────────────────────────────────
with st.spinner("Initializing FIN_TRACE Environment..."):
    alerts_df, customers_df = fetch_metadata()

if alerts_df.empty or customers_df.empty:
    st.error("⚠️  Database Connection Failed. Ensure Backend is Running.")
    st.stop()

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
      <div style="font-size:1.8rem;">🛡️</div>
      <div>
        <div class="sidebar-logo-text">AML Intelligence</div>
        <div class="sidebar-logo-sub">FIN_TRACE · PRO</div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">Operation Mode</div>', unsafe_allow_html=True)
    mode = st.radio("Mode", ["Alert-Based Review", "Customer Exploration"], label_visibility="collapsed")

    # ── LOGIC FOR MODES ──
    if mode == "Alert-Based Review":
        st.markdown('<div class="sidebar-section-label">Select Alert</div>', unsafe_allow_html=True)
        selected_alert_id = st.selectbox(
            "Alert ID", 
            alerts_df["alert_id"].tolist(), 
            label_visibility="collapsed"
        )
        # Get data based on Alert ID
        alert_row_data = alerts_df[alerts_df["alert_id"] == selected_alert_id].iloc[0]
        customer_id = alert_row_data["customer_id"]
        
        # Standardize dictionary
        alert_row = alert_row_data.to_dict()

    else:
        st.markdown('<div class="sidebar-section-label">Select Subject</div>', unsafe_allow_html=True)
        customer_id = st.selectbox(
            "Customer ID", 
            customers_df["customer_id"].tolist(), 
            label_visibility="collapsed"
        )
        selected_alert_id = f"MANUAL-{customer_id}"
        
        # Create Dummy Alert Row for Manual Review
        alert_row = {
            "alert_id": selected_alert_id,
            "alert_type": "Manual Investigation",
            "triggered_rule": "Analyst Initiated",
            "customer_id": customer_id
        }

    # Sidebar Metrics
    st.markdown('<div class="sidebar-section-label">System Status</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div style="display:flex; flex-direction:column; gap:8px; margin-top:0.3rem;">
      <div class="metric-card" style="padding:0.75rem 1rem;">
        <div class="metric-label">Active Alerts</div>
        <div class="metric-value" style="font-size:1.3rem;">{len(alerts_df)}</div>
      </div>
      <div class="metric-card rose" style="padding:0.75rem 1rem;">
        <div class="metric-label">High-Risk Users</div>
        <div class="metric-value rose" style="font-size:1.3rem;">{(customers_df["risk_rating"] == "High").sum()}</div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:2rem; padding-top:1rem; border-top:1px solid rgba(46,202,208,0.1); font-size:0.6rem; color:#5E7490; font-family:'IBM Plex Mono';">
      CONFIDENTIAL · BSA/AML §4.3
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  MAIN CONTENT PREP
# ─────────────────────────────────────────────
cust_match = customers_df[customers_df["customer_id"] == customer_id]
if cust_match.empty:
    st.error(f"Customer {customer_id} not found in database.")
    st.stop()

cust_row = cust_match.iloc[0]
txn_data = fetch_transactions(customer_id)

# ─────────────────────────────────────────────
#  TOP HEADER
# ─────────────────────────────────────────────
risk = cust_row.get("risk_rating", "Low")
country = cust_row.get("country", "Unknown")
sev_badge = "rose" if risk == "High" else ("amber" if risk == "Medium" else "teal")

st.markdown(f"""
<div class="top-header">
  <div>
    <h1>Suspicious Activity Report</h1>
    <p>Anti-Money Laundering Intelligence Platform · Compliance Division · FIN_TRACE</p>
  </div>
  <div class="badge-row">
    <span class="badge badge-teal">{selected_alert_id}</span>
    <span class="badge badge-{sev_badge}">{risk} Risk</span>
    <span class="badge badge-amber">{alert_row['alert_type']}</span>
    <span class="badge badge-teal">{country}</span>
  </div>
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  KPI ROW
# ─────────────────────────────────────────────
vol = txn_data['amount'].sum() if not txn_data.empty else 0
max_val = txn_data['amount'].max() if not txn_data.empty else 0
avg_val = txn_data['amount'].mean() if not txn_data.empty else 0
geo_count = txn_data['country'].nunique() if not txn_data.empty and 'country' in txn_data.columns else 0

m1, m2, m3, m4 = st.columns(4)
with m1: metric_card("Total Volume", f"${vol:,.0f}", f"{len(txn_data)} Transactions", "teal")
with m2: metric_card("Peak Transaction", f"${max_val:,.0f}", "Highest single value", "rose", "rose")
with m3: metric_card("Average Value", f"${avg_val:,.0f}", "Mean outbound", "amber", "amber")
with m4: metric_card("Jurisdictions", str(geo_count), "Unique countries", "teal")

# ─────────────────────────────────────────────
#  PROFILE & HISTORY GRID
# ─────────────────────────────────────────────
section_header("SUBJECT PROFILE & ACTIVITY")
col_left, col_right = st.columns([1, 2], gap="large")

with col_left:
    st.markdown(f"""
    <div class="profile-card">
      <div class="profile-avatar">{cust_row['name'][:2].upper()}</div>
      <div style="font-size:1.1rem; font-weight:600; color:#EDF2F7; margin-bottom:0.2rem;">{cust_row['name']}</div>
      <div style="font-size:0.78rem; color:#A8B8CC; margin-bottom:1.2rem;">{cust_row['occupation']} · {country}</div>

      <div class="profile-row"><span class="profile-row-label">Customer ID</span><span class="profile-row-value" style="color:#2ECAD0; font-family:'IBM Plex Mono';">{customer_id}</span></div>
      <div class="profile-row"><span class="profile-row-label">Risk Rating</span><span class="profile-row-value">{risk}</span></div>
      <div class="profile-row"><span class="profile-row-label">Trigger Rule</span><span class="profile-row-value">{alert_row['triggered_rule']}</span></div>
      <div class="profile-row"><span class="profile-row-label">Alert Type</span><span class="profile-row-value">{alert_row['alert_type']}</span></div>
    </div>""", unsafe_allow_html=True)

with col_right:
    if txn_data.empty:
        st.markdown('<div class="info-box">No transactions found for this subject.</div>', unsafe_allow_html=True)
    else:
        df_show = txn_data.copy()
        if "date" in df_show.columns: df_show["date"] = df_show["date"].dt.strftime("%d %b %Y")
        if "amount" in df_show.columns: df_show["amount"] = df_show["amount"].apply(lambda x: f"${x:,.2f}")
        
        # Select & Rename cols for display
        display_cols = {"txn_id": "TXN ID", "receiver": "Receiver", "amount": "Amount", "date": "Date", "country": "Country"}
        cols_to_use = [c for c in display_cols.keys() if c in df_show.columns]
        df_show = df_show[cols_to_use].rename(columns=display_cols)

        st.dataframe(df_show, use_container_width=True, height=350, hide_index=True)

# ─────────────────────────────────────────────
#  SAR GENERATION
# ─────────────────────────────────────────────
section_header("AI NARRATIVE SYNTHESIS")

st.markdown("""
<div class="info-box">
  <strong>System Ready:</strong> Click below to generate a compliance-grade Suspicious Activity Report (SAR) 
  narrative based on the visible transaction history and subject profile.
</div>""", unsafe_allow_html=True)

col_btn, _ = st.columns([1, 3])
with col_btn:
    generate_clicked = st.button("⚡ Generate SAR Narrative", use_container_width=True)

if generate_clicked:
    with st.spinner("Analyzing patterns & generating narrative..."):
        try:
            # Fix Dates for JSON serialization
            txn_send = txn_data.copy()
            if "date" in txn_send.columns:
                txn_send["date"] = txn_send["date"].astype(str)

            payload = {
                "customer": cust_row.to_dict(),
                "transactions": txn_send.to_dict(orient="records"),
                "alert": alert_row
            }

            response = requests.post(BACKEND_GENERATE, json=payload, timeout=60)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    st.session_state["sar_narrative"] = data["sar_report"]
                    st.session_state["active_alert"] = selected_alert_id
                else:
                    st.error(f"Logic Error: {data.get('message')}")
            else:
                st.error(f"API Error: {response.status_code}")

        except Exception as e:
            st.error(f"Connection Failed: {e}")

# ─────────────────────────────────────────────
#  OUTPUT & AUDIT
# ─────────────────────────────────────────────
if st.session_state.get("sar_narrative") and st.session_state.get("active_alert") == selected_alert_id:
    
    nar = st.session_state["sar_narrative"]
    
    st.markdown(f"""
    <div class="narrative-container">
      <div class="narrative-text">{nar.replace(chr(10), '<br>')}</div>
    </div>""", unsafe_allow_html=True)
    
    st.markdown('<div class="narrative-hint">AI-drafted content. Review required before FinCEN submission.</div>', unsafe_allow_html=True)

    d1, d2, _ = st.columns([1, 1, 3])
    with d1:
        st.download_button(
            "⬇ Export Narrative",
            data=nar,
            file_name=f"SAR_{selected_alert_id}.txt",
            mime="text/plain",
            use_container_width=True
        )
    with d2:
        st.download_button(
            "⬇ Export Transactions",
            data=txn_data.to_csv(index=False),
            file_name=f"TXN_{customer_id}.csv",
            mime="text/csv",
            use_container_width=True
        )

    # AUDIT PANEL
    show_audit_panel(selected_alert_id)

elif not generate_clicked:
    st.markdown("""
    <div class="empty-state">
      <span>AWAITING GENERATION · CLICK BUTTON ABOVE</span>
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown(f"""
<div class="sar-footer">
  <div class="sar-footer-l">
    FIN_TRACE INTELLIGENCE · GENERATED {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}
  </div>
  <div class="sar-footer-r">CONFIDENTIAL · AUTHORISED USE ONLY</div>
</div>""", unsafe_allow_html=True)