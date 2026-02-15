from database import SessionLocal
from models import Customer, Transaction, Alert

def load_case(alert_id):

    db = SessionLocal()

    # 1️⃣ Get alert
    alert = db.query(Alert).filter(Alert.alert_id == alert_id).first()

    if not alert:
        return None

    customer_id = alert.customer_id

    # 2️⃣ Get customer
    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    # 3️⃣ Get transactions
    txns = db.query(Transaction).filter(
        Transaction.sender == customer_id
    ).all()

    # Convert objects to dictionaries
    customer_dict = {
        "customer_id": customer.customer_id,
        "name": customer.name,
        "risk_rating": customer.risk_rating,
        "occupation": customer.occupation,
        "country": customer.country
    }

    transactions_list = []
    for t in txns:
        transactions_list.append({
            "txn_id": t.txn_id,
            "sender": t.sender,
            "receiver": t.receiver,
            "amount": float(t.amount),
            "txn_date": str(t.txn_date),
            "country": t.country
        })

    db.close()

    return {
        "customer": customer_dict,
        "transactions": transactions_list
    }
