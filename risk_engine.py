def calculate_risk(customer, transactions, alert):
    score = 0

    # ───── Base Risk From Customer Profile ─────
    rating = customer.get("risk_rating", "Low")

    if rating == "High":
        score += 40
    elif rating == "Medium":
        score += 25
    else:
        score += 10

    # ───── Transaction Amount Risk ─────
    total = sum(float(t.get("amount", 0)) for t in transactions)

    if total > 500000:
        score += 30
    elif total > 250000:
        score += 20
    elif total > 100000:
        score += 10

    # ───── Cross-Border Risk ─────
    countries = {t.get("country") for t in transactions if t.get("country")}
    if len(countries) > 1:
        score += 15

    # ───── High Risk Geography ─────
    high_risk = {"UAE", "Singapore"}
    if any(c in high_risk for c in countries):
        score += 10

    # ───── Alert Severity ─────
    alert_type = alert.get("alert_type", "")
    if alert_type in ["Rapid Movement", "Structuring", "Offshore Transfer"]:
        score += 15

    return min(score, 100)
