import json
from datetime import datetime, timezone

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]
print(f"Total messages: {len(messages)}")

last_24h_msgs = [m for m in messages if m.get("is_last_24h")]
print(f"Last 24h messages: {len(last_24h_msgs)}")

for m in last_24h_msgs:
    print("-" * 80)
    print(f"ID: {m['id']} | Date: {m['utc_timestamp']} | From: {m['from']}")
    print(f"Subject: {m['subject']}")
    print(f"Snippet: {m['snippet']}")
    body = m.get('body', '')
    if body:
        print("Body preview:")
        lines = [line for line in body.splitlines() if line.strip()]
        for l in lines[:10]:
            print(f"  {l}")

