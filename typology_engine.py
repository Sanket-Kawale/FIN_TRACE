def detect_typology(customer, txns):

    total = sum(float(t.get("amount", 0)) for t in txns)
    countries = {t.get("country") for t in txns if t.get("country")}
    amounts = [float(t.get("amount", 0)) for t in txns]

    # ───── Structuring (Smurfing) ─────
    small_txns = [a for a in amounts if 9000 <= a <= 10000]
    if len(small_txns) >= 3:
        return "Structuring (Smurfing) pattern detected — multiple transactions below reporting threshold."

    # ───── Layering ─────
    if len(countries) >= 2 and len(txns) >= 4:
        return "Layering behaviour detected — funds moved across multiple jurisdictions."

    # ───── Mule Account ─────
    if total > 500000 and len(txns) <= 2:
        return "Possible mule account — large value rapid movement."

    return "No clear laundering typology detected."
