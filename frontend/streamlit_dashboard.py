

"""
AML SAR Generator Dashboard
Author: Senior Streamlit Developer
Data:   Live from github.com/Sanket-Kawale/FIN_TRACE
"""

import streamlit as st
import pandas as pd
import requests
from datetime import datetime
from audit_viewer import show_audit_panel

BACKEND_URL = "http://127.0.0.1:8000/generate"



# ─────────────────────────────────────────────
#  PAGE CONFIG  (must be first Streamlit call)
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AML · SAR Generator",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@300;400;500;600;700&family=Playfair+Display:wght@700&display=swap');

:root {
  --navy:      #0A0F1E;
  --navy-mid:  #0F1729;
  --navy-card: #131E33;
  --teal:      #2ECAD0;
  --teal-dim:  #1A8F94;
  --amber:     #F5A623;
  --rose:      #E8526A;
  --slate:     #A8B8CC;
  --slate-dim: #5E7490;
  --white:     #EDF2F7;
  --border:    rgba(46,202,208,0.15);
}

html, body, [class*="css"] {
  font-family: 'IBM Plex Sans', sans-serif;
  background-color: var(--navy) !important;
  color: var(--white) !important;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 2.5rem 3rem !important; max-width: 1400px !important; }

::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--navy-mid); }
::-webkit-scrollbar-thumb { background: var(--teal-dim); border-radius: 3px; }

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
  background: var(--navy-mid) !important;
  border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] .block-container { padding: 1.5rem 1rem !important; }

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

[data-testid="stSidebar"] [data-testid="stSelectbox"] > div > div {
  background: var(--navy-card) !important;
  border: 1px solid var(--border) !important;
  color: var(--white) !important;
  border-radius: 6px !important;
  font-family: 'IBM Plex Mono', monospace !important;
  font-size: 0.85rem !important;
}

/* ── TOP HEADER ── */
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
.badge-teal  { background:rgba(46,202,208,0.12); color:var(--teal);  border:1px solid rgba(46,202,208,0.3); }
.badge-amber { background:rgba(245,166,35,0.12); color:var(--amber); border:1px solid rgba(245,166,35,0.3); }
.badge-rose  { background:rgba(232,82,106,0.12); color:var(--rose);  border:1px solid rgba(232,82,106,0.3); }

/* ── METRIC CARDS ── */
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
.metric-sub { font-size:0.72rem; color:var(--slate-dim); margin-top:0.3rem; }

/* ── SECTION HEADERS ── */
.section-header { display:flex; align-items:center; gap:10px; margin:2rem 0 1rem 0; }
.section-header-line { flex:1; height:1px; background:linear-gradient(90deg, var(--border), transparent); }
.section-header-text {
  font-family:'IBM Plex Mono',monospace; font-size:0.65rem;
  letter-spacing:0.2em; text-transform:uppercase; color:var(--teal); white-space:nowrap;
}

/* ── PROFILE CARD ── */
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
.profile-name { font-size:1.1rem; font-weight:600; color:var(--white); margin-bottom:0.2rem; }
.profile-occupation { font-size:0.78rem; color:var(--slate); margin-bottom:1.2rem; }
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

/* ── PILLS ── */
.risk-pill {
  display:inline-block; font-family:'IBM Plex Mono',monospace;
  font-size:0.65rem; letter-spacing:0.1em; text-transform:uppercase;
  padding:3px 10px; border-radius:20px; font-weight:600;
}
.risk-High   { background:rgba(232,82,106,0.15); color:var(--rose);  border:1px solid rgba(232,82,106,0.35); }
.risk-Medium { background:rgba(245,166,35,0.15); color:var(--amber); border:1px solid rgba(245,166,35,0.35); }
.risk-Low    { background:rgba(46,202,208,0.12); color:var(--teal);  border:1px solid rgba(46,202,208,0.3); }

.alert-pill {
  display:inline-block; font-family:'IBM Plex Mono',monospace;
  font-size:0.65rem; padding:3px 10px; border-radius:4px;
  background:rgba(245,166,35,0.12); color:var(--amber);
  border:1px solid rgba(245,166,35,0.35); font-weight:500;
}

/* ── DATAFRAME ── */
[data-testid="stDataFrame"] {
  border:1px solid var(--border) !important;
  border-radius:10px !important; overflow:hidden !important;
}
[data-testid="stDataFrame"] table {
  font-family:'IBM Plex Mono',monospace !important; font-size:0.75rem !important;
}
[data-testid="stDataFrame"] thead tr th {
  background:rgba(46,202,208,0.07) !important; color:var(--teal) !important;
  font-size:0.6rem !important; letter-spacing:0.12em !important;
  text-transform:uppercase !important; border-bottom:1px solid var(--border) !important;
}
[data-testid="stDataFrame"] tbody tr:hover td { background:rgba(46,202,208,0.04) !important; }

/* ── AI NARRATIVE ── */
.narrative-container {
  background:var(--navy-card); border:1px solid var(--border);
  border-radius:10px; padding:1.8rem 2rem; margin-top:0.5rem;
}
.narrative-text { font-size:0.87rem; line-height:1.8; color:var(--slate); }
.narrative-text strong { color:var(--white); font-weight:600; }
.narrative-hint { font-size:0.75rem; color:var(--slate-dim); font-style:italic; margin-top:0.6rem; }

/* ── BUTTONS ── */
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

/* ── INFO / WARN BOXES ── */
.info-box {
  background:rgba(46,202,208,0.06); border:1px solid rgba(46,202,208,0.2);
  border-left:3px solid var(--teal); border-radius:6px;
  padding:0.8rem 1.1rem; font-size:0.8rem; color:var(--slate); margin:0.5rem 0 1.2rem 0;
}
.warn-box {
  background:rgba(245,166,35,0.06); border:1px solid rgba(245,166,35,0.2);
  border-left:3px solid var(--amber); border-radius:6px;
  padding:0.8rem 1.1rem; font-size:0.8rem; color:var(--slate); margin:0.5rem 0 1.2rem 0;
}

/* ── EMPTY STATE ── */
.empty-state {
  height:80px; display:flex; align-items:center; justify-content:center;
  border:1px dashed rgba(46,202,208,0.2); border-radius:10px; margin-top:0.5rem;
}
.empty-state span {
  font-family:'IBM Plex Mono',monospace; font-size:0.7rem;
  color:var(--slate-dim); letter-spacing:0.1em;
}

/* ── FOOTER ── */
.sar-footer {
  margin-top:3rem; padding-top:1.2rem; border-top:1px solid var(--border);
  display:flex; justify-content:space-between; align-items:center;
}
.sar-footer-l { font-family:'IBM Plex Mono',monospace; font-size:0.6rem;
                 color:var(--slate-dim); letter-spacing:0.1em; }
.sar-footer-r { font-size:0.65rem; color:var(--slate-dim); }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  GITHUB RAW DATA URLs
# ─────────────────────────────────────────────
URL_CUSTOMERS    = "https://raw.githubusercontent.com/Sanket-Kawale/FIN_TRACE/refs/heads/main/customer.csv"
URL_ALERTS       = "https://raw.githubusercontent.com/Sanket-Kawale/FIN_TRACE/refs/heads/main/alerts.csv"
URL_TRANSACTIONS = "https://raw.githubusercontent.com/Sanket-Kawale/FIN_TRACE/refs/heads/main/transactions.csv"

# ─────────────────────────────────────────────
#  DATA LOADING
# ─────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def load_data():
    customers    = pd.read_csv(URL_CUSTOMERS)
    alerts       = pd.read_csv(URL_ALERTS)
    transactions = pd.read_csv(URL_TRANSACTIONS)

    customers.columns    = customers.columns.str.strip()
    alerts.columns       = alerts.columns.str.strip()
    transactions.columns = transactions.columns.str.strip()

    # Parse dates stored as DD-MM-YYYY
    transactions["date"] = pd.to_datetime(
        transactions["date"], format="%d-%m-%Y", errors="coerce"
    )
    return customers, alerts, transactions


# ─────────────────────────────────────────────
#  HELPERS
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
    return f'<span class="risk-pill risk-{rating}">{rating}</span>'





# ─────────────────────────────────────────────
#  LOAD DATA
# ─────────────────────────────────────────────
with st.spinner("Loading intelligence data from FIN_TRACE repository…"):
    customers, alerts, transactions = load_data()

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
      <div style="font-size:1.8rem;">🛡️</div>
      <div>
        <div class="sidebar-logo-text">AML Intelligence</div>
        <div class="sidebar-logo-sub">SAR Generator · FIN_TRACE</div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">Select Alert</div>', unsafe_allow_html=True)
    selected_alert_id = st.selectbox(
        "Alert ID",
        alerts["alert_id"].tolist(),
        label_visibility="collapsed",
    )

    st.markdown('<div class="sidebar-section-label">Queue Overview</div>', unsafe_allow_html=True)
    high_risk_n = (customers["risk_rating"] == "High").sum()
    st.markdown(f"""
    <div style="display:flex; flex-direction:column; gap:8px; margin-top:0.3rem;">
      <div class="metric-card" style="padding:0.75rem 1rem;">
        <div class="metric-label">Total Alerts</div>
        <div class="metric-value" style="font-size:1.3rem;">{len(alerts)}</div>
      </div>
      <div class="metric-card rose" style="padding:0.75rem 1rem;">
        <div class="metric-label">High-Risk Customers</div>
        <div class="metric-value rose" style="font-size:1.3rem;">{high_risk_n}</div>
      </div>
      <div class="metric-card amber" style="padding:0.75rem 1rem;">
        <div class="metric-label">Total Transactions</div>
        <div class="metric-value amber" style="font-size:1.3rem;">{len(transactions)}</div>
      </div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section-label">Alert Types</div>', unsafe_allow_html=True)
    for atype, cnt in alerts["alert_type"].value_counts().items():
        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; padding:0.35rem 0;
                    border-bottom:1px solid rgba(46,202,208,0.06); font-size:0.75rem;">
          <span style="color:#A8B8CC;">{atype}</span>
          <span style="font-family:'IBM Plex Mono',monospace; color:#2ECAD0;">{cnt}</span>
        </div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:2rem; padding-top:1rem; border-top:1px solid rgba(46,202,208,0.1);">
      <div style="font-size:0.62rem; color:#5E7490; font-family:'IBM Plex Mono',monospace;
                  letter-spacing:0.08em; line-height:1.6;">
        CONFIDENTIAL — FOR AUTHORIZED COMPLIANCE PERSONNEL ONLY<br>
        BSA/AML Policy §4.3 · FinCEN SAR Filing
      </div>
    </div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  FETCH LINKED RECORDS
# ─────────────────────────────────────────────
alert_row   = alerts[alerts["alert_id"] == selected_alert_id].iloc[0]
customer_id = alert_row["customer_id"]
cust_match  = customers[customers["customer_id"] == customer_id]

if cust_match.empty:
    st.error(f"No customer record found for customer_id: **{customer_id}**")
    st.stop()

cust_row = cust_match.iloc[0]

# Transactions sent by this customer
txn_data     = transactions[transactions["sender"] == customer_id].copy()
txn_received = transactions[transactions["receiver"] == customer_id]

# ─────────────────────────────────────────────
#  TOP HEADER
# ─────────────────────────────────────────────
risk = cust_row["risk_rating"]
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
    <span class="badge badge-teal">{cust_row.get('country', '')}</span>
  </div>
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TOP METRICS ROW
# ─────────────────────────────────────────────
m1, m2, m3, m4 = st.columns(4)
with m1:
    metric_card(
        "Total Transaction Volume",
        f"${txn_data['amount'].sum():,.0f}" if not txn_data.empty else "$0",
        f"{len(txn_data)} outbound transactions found",
        val_cls="teal",
    )
with m2:
    max_val = txn_data["amount"].max() if not txn_data.empty else 0
    metric_card("Largest Single Transaction", f"${max_val:,.0f}",
                "Peak outbound value", val_cls="rose", card_cls="rose")
with m3:
    avg_val = txn_data["amount"].mean() if not txn_data.empty else 0
    metric_card("Average Transaction", f"${avg_val:,.0f}",
                "Mean outbound value", val_cls="amber", card_cls="amber")
with m4:
    geo_n = txn_data["country"].nunique() if not txn_data.empty else 0
    metric_card("Countries Involved", str(geo_n),
                "Geographic spread of activity", val_cls="teal")

# ─────────────────────────────────────────────
#  ALERT DETAILS BAR
# ─────────────────────────────────────────────
section_header("ALERT DETAILS")
st.markdown(f"""
<div class="warn-box">
  <strong style="color:#F5A623;">Triggered Rule:</strong>&nbsp;{alert_row['triggered_rule']}
  &nbsp;·&nbsp;
  <strong style="color:#F5A623;">Alert Type:</strong>&nbsp;{alert_row['alert_type']}
  &nbsp;·&nbsp;
  <strong style="color:#F5A623;">Customer ID:</strong>&nbsp;{customer_id}
  &nbsp;·&nbsp;
  <strong style="color:#F5A623;">Alert ID:</strong>&nbsp;{selected_alert_id}
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TWO-COLUMN LAYOUT
# ─────────────────────────────────────────────
section_header("SUBJECT PROFILE & TRANSACTION HISTORY")
col_left, col_right = st.columns([1, 2], gap="large")

# ── LEFT: Subject Profile ────────────────────
with col_left:
    name     = cust_row["name"]
    initials = "".join([p[0] for p in name.split()[:2]]).upper()
    total_alerts_cust = (alerts["customer_id"] == customer_id).sum()

    st.markdown(f"""
    <div class="profile-card">
      <div class="profile-avatar">{initials}</div>
      <div class="profile-name">{name}</div>
      <div class="profile-occupation">{cust_row['occupation']} · {cust_row.get('country','N/A')}</div>

      <div class="profile-row">
        <span class="profile-row-label">Customer ID</span>
        <span class="profile-row-value"
              style="font-family:'IBM Plex Mono',monospace;font-size:0.75rem;color:#2ECAD0;">
          {customer_id}
        </span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Risk Rating</span>
        <span class="profile-row-value">{risk_pill(risk)}</span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Occupation</span>
        <span class="profile-row-value">{cust_row['occupation']}</span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Country</span>
        <span class="profile-row-value">{cust_row.get('country','N/A')}</span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Alert Type</span>
        <span class="profile-row-value">
          <span class="alert-pill">{alert_row['alert_type']}</span>
        </span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Total Alerts</span>
        <span class="profile-row-value" style="color:#E8526A;font-weight:700;">
          {total_alerts_cust}
        </span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Txns Sent</span>
        <span class="profile-row-value">{len(txn_data)}</span>
      </div>
      <div class="profile-row">
        <span class="profile-row-label">Txns Received</span>
        <span class="profile-row-value">{len(txn_received)}</span>
      </div>
    </div>""", unsafe_allow_html=True)

# ── RIGHT: Transaction Table ─────────────────
with col_right:
    if txn_data.empty:
        st.markdown("""
        <div class="info-box">
          No outbound transactions on record for this customer as sender.
        </div>""", unsafe_allow_html=True)
    else:
        df_show = txn_data.copy()
        df_show["date"]   = df_show["date"].dt.strftime("%d %b %Y")
        df_show["amount"] = df_show["amount"].apply(lambda x: f"${x:,.2f}")
        df_show = df_show[["txn_id", "receiver", "amount", "date", "country"]]
        df_show.columns = ["TXN ID", "Receiver (Cust ID)", "Amount", "Date", "Country"]
        df_show = df_show.reset_index(drop=True)

        st.dataframe(df_show, use_container_width=True, height=370, hide_index=True)

        s1, s2, s3 = st.columns(3)
        def mini_card(col, label, value, color):
            col.markdown(f"""
            <div style="text-align:center; padding:0.6rem; margin-top:0.5rem;
                        background:rgba(46,202,208,0.05); border-radius:6px;
                        border:1px solid rgba(46,202,208,0.15);">
              <div style="font-family:'IBM Plex Mono',monospace; font-size:0.6rem;
                          color:#5E7490; letter-spacing:0.12em; text-transform:uppercase;">
                {label}</div>
              <div style="font-size:1.1rem; font-weight:700; color:{color}; margin-top:0.2rem;">
                {value}</div>
            </div>""", unsafe_allow_html=True)

        mini_card(s1, "Unique Receivers", txn_data["receiver"].nunique(), "#2ECAD0")
        mini_card(s2, "Countries",        txn_data["country"].nunique(),  "#F5A623")
        mini_card(s3, "Max Amount",       f"${txn_data['amount'].max():,.0f}", "#E8526A")

# ─────────────────────────────────────────────
#  AI NARRATIVE GENERATION
# ─────────────────────────────────────────────
section_header("AI NARRATIVE SYNTHESIS")

st.markdown("""
<div class="info-box">
  Click <strong>Generate SAR Narrative</strong> to produce a compliance-grade narrative
  based on the selected subject, alert, and transaction history.
  Review and edit before FinCEN submission.
</div>""", unsafe_allow_html=True)

btn_col, _ = st.columns([1, 3])
with btn_col:
    generate_clicked = st.button("⚡  Generate SAR Narrative", use_container_width=True)



if generate_clicked:
    with st.spinner("Requesting SAR from backend..."):
        try:

            # ---- FIX: datetime ko string me convert karo ----
            txn_send = txn_data.copy()

            if "date" in txn_send.columns:
                txn_send["date"] = txn_send["date"].astype(str)

            payload = {
                "customer": cust_row.to_dict(),
                "transactions": txn_send.to_dict(orient="records"),
                "alert": alert_row.to_dict()
            }

            response = requests.post(BACKEND_URL, json=payload, timeout=60)

            if response.status_code != 200:
                st.error("Backend HTTP error")
                st.write(response.text)
                st.stop()

            data = response.json()

            if data.get("status") != "success":
                st.error(data.get("message"))
                st.stop()

            st.session_state["sar_narrative"] = data["sar_report"]
            st.session_state["narrative_alert_id"] = selected_alert_id

        except Exception as e:
            st.error(f"Backend connection failed: {e}")




# Render if available for current alert
if (st.session_state.get("sar_narrative")
        and st.session_state.get("narrative_alert_id") == selected_alert_id):

    nar = st.session_state["sar_narrative"]
    st.markdown(f"""
    <div class="narrative-container">
      <div class="narrative-text">{nar.replace(chr(10), '<br>')}</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("""
    <p class="narrative-hint">
      AI-assisted draft — mandatory review by a Certified AML Specialist (CAMS)
      required before FinCEN submission.
    </p>""", unsafe_allow_html=True)

    dl1, dl2, _ = st.columns([1, 1, 3])
    with dl1:
        st.download_button(
            "⬇  Export Narrative (.txt)",
            data=nar,
            file_name=f"SAR_{selected_alert_id}_{datetime.today().strftime('%Y%m%d')}.txt",
            mime="text/plain",
            use_container_width=True,
        )
    with dl2:
        st.download_button(
            "⬇  Export Transactions (.csv)",
            data=txn_data.to_csv(index=False),
            file_name=f"TXN_{customer_id}_{datetime.today().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    # ⭐ ADD THIS LINE (VERY IMPORTANT)
    show_audit_panel(selected_alert_id)

else:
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
    AML INTELLIGENCE PLATFORM · FIN_TRACE · GENERATED {datetime.today().strftime('%Y-%m-%d %H:%M UTC')}
  </div>
  <div class="sar-footer-r">CONFIDENTIAL — AUTHORISED USE ONLY · BSA/AML §4.3</div>
</div>""", unsafe_allow_html=True)