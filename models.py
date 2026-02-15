from sqlalchemy import Column, String, Integer, Text, Date, Numeric
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String, primary_key=True)
    name = Column(String)
    risk_rating = Column(String)
    occupation = Column(String)
    country = Column(String)


class Transaction(Base):
    __tablename__ = "transactions"

    txn_id = Column(String, primary_key=True)
    sender = Column(String)
    receiver = Column(String)
    amount = Column(Numeric)
    txn_date = Column(Date)
    country = Column(String)


class Alert(Base):
    __tablename__ = "alerts"

    alert_id = Column(String, primary_key=True)
    customer_id = Column(String)
    alert_type = Column(String)
    triggered_rule = Column(Text)


class SarReport(Base):
    __tablename__ = "sar_reports"

    sar_id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String)
    alert_id = Column(String)
    narrative = Column(Text)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    log_id = Column(Integer, primary_key=True, index=True)
    sar_id = Column(Integer)
    action = Column(String)
    performed_by = Column(String)
