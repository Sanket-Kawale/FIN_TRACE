import pandas as pd

def load_case(alert_id):

    customers = pd.read_csv("data/customers.csv")
    transactions = pd.read_csv("data/transactions.csv")
    alerts = pd.read_csv("data/alerts.csv")

    alert = alerts[alerts["alert_id"] == alert_id].iloc[0]
    customer_id = alert["customer_id"]

    customer = customers[customers["customer_id"] == customer_id].iloc[0].to_dict()
    txns = transactions[transactions["customer_id"] == customer_id].to_dict(orient="records")

    return {"customer": customer, "transactions": txns}
