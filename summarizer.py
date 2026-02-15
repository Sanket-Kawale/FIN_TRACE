def summarize(txns):

    total = sum(t["amount"] for t in txns)
    credits = len([t for t in txns if t["type"]=="credit"])
    countries = list(set(t["country"] for t in txns))

    return f"""
Total amount: {total}
Incoming transfers: {credits}
Countries involved: {countries}
"""
