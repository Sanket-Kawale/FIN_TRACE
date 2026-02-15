def detect_typology(customer, txns):

    incoming = [t for t in txns if t["type"]=="credit"]
    foreign_txns = [t for t in txns if t["country"]!="India"]

    evidence = []
    mapping = {}

    if len(incoming) > 2:
        evidence.append("Large number of incoming transfers")
        mapping["Large number of incoming transfers"] = f"{len(incoming)} credit transactions detected"

    if len(foreign_txns) > 0:
        evidence.append("International transfer detected")
        mapping["International transfer detected"] = f"Transactions found in countries: {list(set(t['country'] for t in foreign_txns))}"

    return {
        "typology": "Potential layering activity",
        "evidence": evidence,
        "mapping": mapping
    }
