import json
import streamlit as st
from pathlib import Path

AUDIT_FILE = Path("../audit_log.json")   # backend root me hai

def load_audit():
    if not AUDIT_FILE.exists():
        return []

    try:
        with open(AUDIT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def show_audit_panel(selected_alert_id):

    import json, os

    if not os.path.exists("audit_log.json"):
        return

    with open("audit_log.json", "r") as f:
        logs = json.load(f)

    case = next((x for x in reversed(logs) if x["case_id"] == selected_alert_id), None)

    if not case:
        return

    risk = case["risk_score"]

    if risk >= 80:
        risk_color = "#E8526A"
        risk_label = "HIGH RISK"
    elif risk >= 60:
        risk_color = "#F5A623"
        risk_label = "MEDIUM RISK"
    else:
        risk_color = "#2ECAD0"
        risk_label = "LOW RISK"

    st.markdown(f"""
    <div style="
        margin-top:40px;
        padding:28px;
        border-radius:14px;
        background: linear-gradient(145deg,#111827,#0B1220);
        border:1px solid rgba(46,202,208,0.15);
    ">

        <div style="font-size:1.5rem;font-weight:700;margin-bottom:20px;">
        🧾 Investigation Trace
        </div>

        <div style="display:flex;gap:40px;align-items:center;margin-bottom:25px;">

            <div>
                <div style="font-size:0.75rem;color:#9CA3AF;">Risk Score</div>
                <div style="font-size:2.4rem;font-weight:800;color:{risk_color}">
                    {risk}/100
                </div>
                <div style="font-size:0.7rem;color:{risk_color};letter-spacing:1px;">
                    {risk_label}
                </div>
            </div>

            <div>
                <div style="font-size:0.75rem;color:#9CA3AF;">Customer</div>
                <div style="font-size:1.1rem;font-weight:600;">
                    {case["customer"]}
                </div>
            </div>

        </div>

        <div style="margin-top:15px;">
            <div style="font-size:0.8rem;color:#9CA3AF;margin-bottom:6px;">
            Typology Detected
            </div>

            <div style="
                padding:12px 16px;
                background:rgba(232,82,106,0.12);
                border-left:4px solid #E8526A;
                border-radius:8px;
                font-weight:500;
            ">
                {case["typology"]}
            </div>
        </div>

        <div style="margin-top:20px;">
            <div style="font-size:0.8rem;color:#9CA3AF;margin-bottom:6px;">
            Reason Flagged
            </div>

            <div style="
                padding:12px 16px;
                background:rgba(245,166,35,0.12);
                border-left:4px solid #F5A623;
                border-radius:8px;
                font-weight:500;
            ">
                {case["summary"]}
            </div>
        </div>

        <div style="
            margin-top:18px;
            font-size:0.7rem;
            color:#6B7280;
            border-top:1px solid rgba(255,255,255,0.05);
            padding-top:10px;
        ">
            Decision Time: {case["timestamp"]}
        </div>

    </div>
    """, unsafe_allow_html=True)