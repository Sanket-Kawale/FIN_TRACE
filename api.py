from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
from sar_service import generate_case

app = FastAPI()

class SARRequest(BaseModel):
    customer: Dict
    transactions: List[Dict]
    alert: Dict

@app.post("/generate")
def generate_sar(data: SARRequest):
    try:
        report = generate_case({
            "customer": data.customer,
            "transactions": data.transactions,
            "alert": data.alert
        })

        return {
            "status": "success",
            "sar_report": report
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}
