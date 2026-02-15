import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("audit_log.json")


def save_audit(case_id, customer, risk_score, typology, summary):
    """
    Stores every SAR generation event for explainability
    """

    log_entry = {
        "case_id": case_id,
        "customer": customer.get("name"),
        "risk_score": risk_score,
        "typology": typology,
        "summary": summary,
        "timestamp": datetime.utcnow().isoformat()
    }

    # create file if not exists
    if not LOG_FILE.exists():
        with open(LOG_FILE, "w") as f:
            json.dump([], f)

    # append log
    with open(LOG_FILE, "r+") as f:
        data = json.load(f)
        data.append(log_entry)
        f.seek(0)
        json.dump(data, f, indent=4)
