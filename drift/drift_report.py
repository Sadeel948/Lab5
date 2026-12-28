import json
import urllib.request

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

from src import schema

reference = pd.read_csv("data/churn_v1.csv")[schema.FEATURES].dropna()
current = reference.sample(500, random_state=42).copy()

# Deliberate shift: newer customers, higher bills, more support calls
current["tenure_months"] = (current["tenure_months"] // 4).astype(int)
current["monthly_charges"] = (current["monthly_charges"] * 1.4).clip(upper=1000)
current["support_calls"] = (current["support_calls"] + 3).clip(upper=50).astype(int)
current["contract"] = "month-to-month"

for row in current.to_dict(orient="records"):
    request = urllib.request.Request(
        "http://127.0.0.1/predict", json.dumps(row).encode(), {"Content-Type": "application/json"}
    )
    urllib.request.urlopen(request, timeout=10).read()

Report([DataDriftPreset()]).run(current_data=current, reference_data=reference).save_html("drift/drift_report.html")
print("Sent 500 shifted requests; report saved to drift/drift_report.html")
