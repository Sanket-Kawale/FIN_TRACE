import json, os
from datetime import datetime

def save_log(case_id, typology, prompt, output):

    log = {
        "case": case_id,
        "typology": typology["typology"],
        "evidence": typology["evidence"],
        "evidence_mapping": typology["mapping"],
        "prompt": prompt,
        "output": output,
        "time": str(datetime.now())
    }

    os.makedirs("logs", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    # Save JSON audit
    with open(f"logs/{case_id}.json","w") as f:
        json.dump(log,f,indent=4)

    # -------- Clean placeholders --------
    today = datetime.now().strftime("%d %B %Y")

    clean_output = output.replace("[Current Date]", today)\
                         .replace("[Your Name]", "Automated AML System")\
                         .replace("[Your Email Address]", "compliance@bank.ai")\
                         .replace("[Your Phone Number]", "+91-0000000000")

    # Save readable report
    with open(f"reports/{case_id}.txt","w",encoding="utf-8") as f:
        f.write("SUSPICIOUS ACTIVITY REPORT\n")
        f.write("="*40 + "\n\n")
        f.write(clean_output)
