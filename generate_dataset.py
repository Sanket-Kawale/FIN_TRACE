import pandas as pd
import random
from faker import Faker

fake = Faker()

# ---------------------------
# 1️⃣ Generate Customers
# ---------------------------

num_customers = 50
customers = []

risk_levels = ["Low", "Medium", "High"]
occupations = ["Trader", "Consultant", "Business Owner", "Freelancer", "Real Estate Agent"]
countries = ["India", "UAE", "Singapore", "UK", "USA"]

for i in range(1, num_customers + 1):
    customers.append([
        f"C{i:03}",
        fake.name(),
        random.choice(risk_levels),
        random.choice(occupations),
        random.choice(countries)
    ])

customer_df = pd.DataFrame(customers, columns=[
    "customer_id", "name", "risk_rating", "occupation", "country"
])

customer_df.to_csv("customer.csv", index=False)


# ---------------------------
# 2️⃣ Generate Transactions
# ---------------------------

num_transactions = 200
transactions = []

for i in range(1, num_transactions + 1):
    sender = random.choice(customer_df["customer_id"].tolist())
    receiver = random.choice(customer_df["customer_id"].tolist())

    amount = random.randint(1000, 500000)

    transactions.append([
        f"T{i:05}",
        sender,
        receiver,
        amount,
        fake.date_this_year(),
        random.choice(countries)
    ])

txn_df = pd.DataFrame(transactions, columns=[
    "txn_id", "sender", "receiver", "amount", "date", "country"
])

txn_df.to_csv("transactions.csv", index=False)


# ---------------------------
# 3️⃣ Generate Alerts
# ---------------------------

num_alerts = 20
alerts = []

alert_types = ["Structuring", "High Risk Geography", "Rapid Movement", "Offshore Transfer"]
rules = [
    "Multiple deposits below threshold",
    "Transfer to high-risk country",
    "Large transaction spike",
    "Rapid outward transfer after deposit"
]

for i in range(1, num_alerts + 1):
    customer_id = random.choice(customer_df["customer_id"].tolist())

    alerts.append([
        f"A{i:04}",
        customer_id,
        random.choice(alert_types),
        random.choice(rules)
    ])

alerts_df = pd.DataFrame(alerts, columns=[
    "alert_id", "customer_id", "alert_type", "triggered_rule"
])

alerts_df.to_csv("alerts.csv", index=False)

print("✅ Dataset Generated Successfully!")
