import requests
import pandas as pd

API_URL = "https://magento.apollo247.com/v1/generic"
TOKEN = "2o1kd4bjapqifpb27fy7tnbivu8bqo1d"  # your Bearer token

# Read params from params.txt (one per line)
with open("params.txt", "r") as f:
    params_list = [line.strip() for line in f if line.strip()]

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

results = []

for idx, param in enumerate(params_list, start=1):
    payload = {"params": param}
    try:
        resp = requests.post(API_URL, headers=headers, json=payload, timeout=20)
        data = resp.json()
        results.append({"param": param, "status": resp.status_code, "response": data})
        print(f"[{idx}/{len(params_list)}] {param} → {resp.status_code}")
    except Exception as e:
        results.append({"param": param, "status": "error", "response": str(e)})
        print(f"[{idx}/{len(params_list)}] {param} → ERROR: {e}")

# Save all results to Excel
df = pd.DataFrame(results)
df.to_excel("generic_responses4.xlsx", index=False)
print("\n✅ Done! Check generic_responses.xlsx in your folder.")
