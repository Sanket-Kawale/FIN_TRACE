from risk_engine import calculate_risk
from typology_engine import detect_typology
from audit_logger import save_audit
from database import SessionLocal
from models import SarReport


def safe_amount(value):
    """Prevents crash if amount is string / null"""
    try:
        return float(value)
    except:
        return 0.0


def generate_case(case):

    # ───── Extract Data ─────
    customer = case.get("customer", {})
    transactions = case.get("transactions", [])
    alert = case.get("alert", {})

    name = customer.get("name", "Unknown")
    risk = customer.get("risk_rating", "Unknown")

    # ───── Transaction Calculations ─────
    total_amount = sum(safe_amount(t.get("amount")) for t in transactions)

    countries = sorted({
        t.get("country") for t in transactions
        if t.get("country")
    })

    # ───── Rule Based Suspicion ─────
    if len(transactions) > 5 and total_amount > 300000:
        suspicion = "High transaction frequency with large value movement detected."
    elif len(countries) > 1:
        suspicion = "Cross-border fund movement detected."
    elif total_amount > 400000:
        suspicion = "Unusually high value transaction inconsistent with customer profile."
    else:
        suspicion = "No major suspicious behaviour detected."

    # ───── Risk + Typology Engines ─────
    risk_score = calculate_risk(customer, transactions, alert)
    typology = detect_typology(customer, transactions)

    # ───── SAR REPORT ─────
    report = f"""
Suspicious Activity Report (SAR)

Customer:
{name}, risk level: {risk}

Risk Assessment:
Calculated Risk Score: {risk_score}/100

Alert Type:
{alert.get("alert_type", "N/A")}

Transaction Summary:
Total amount: ${total_amount:,.0f}
Transactions: {len(transactions)}
Countries involved: {", ".join(countries) if countries else "N/A"}

Summary:
Customer triggered rule: {alert.get("triggered_rule", "N/A")}.
{suspicion}

Typology Detection:
{typology}

Recommendation:
Further investigation and enhanced due diligence recommended.
"""

    # ───── ALWAYS SAVE AUDIT (critical for compliance systems) ─────
    try:
        save_audit(
            case_id=alert.get("alert_id", "unknown"),
            customer=customer,
            risk_score=risk_score,
            typology=typology,
            summary=suspicion
        )
    except Exception as e:
        print("Audit logging failed:", e)

            # ───── SAVE SAR TO DATABASE ─────
    try:
        db = SessionLocal()

        new_sar = SarReport(
            customer_id=customer.get("customer_id"),
            alert_id=alert.get("alert_id"),
            narrative=report
        )

        db.add(new_sar)
        db.commit()
        db.refresh(new_sar)

        db.close()

    except Exception as e:
        print("SAR save failed:", e)

    return report
