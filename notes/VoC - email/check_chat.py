import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]

for m in messages:
    if "norsyazana" in m["subject"].lower() and "chat" in m["subject"].lower():
        print("=== NORSYAZANA CHAT ===")
        print(m["body"])

for m in messages:
    if "kamith" in m["subject"].lower() and "chat" in m["subject"].lower():
        print("=== KAMITH CHAT ===")
        print(m["body"])

