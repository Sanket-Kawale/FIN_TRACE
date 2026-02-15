from sar_service import generate_case
from data_loader import load_case


# FastAPI ke liye function banana zaroori hai
def generate_sar(alert_id: int):

    # load case data
    case = load_case(alert_id)

    if case is None:
        raise Exception("Case not found")

    # generate SAR text
    report = generate_case(case)

    return report
