import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

msgs = data["messages"]
new_thread_ids = [
    "1a1e4db9ec8f1537",
    "1a1e4a1779ce7a7e",
    "1a1cbb2acff08231",
    "1a1e4b42fa6fe8f7",
    "1a1e4ad26f81a6f2",
    "1a1e4acb955281e0"
]

for m in msgs:
    if m.get("threadId") in new_thread_ids:
        print("="*80)
        print(f"ID: {m['id']} | Thread: {m['threadId']} | Date: {m['date']} | From: {m['from']}")
        print(f"Subject: {m['subject']}")
        print(f"Snippet: {m['snippet']}")
        print("Body:")
        print(m.get("body", "")[:2000])
