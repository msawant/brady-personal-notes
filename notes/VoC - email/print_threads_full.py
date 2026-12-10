import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]

def full_thread(subject_keyword):
    print("=" * 80)
    print(f"=== FULL THREAD: {subject_keyword} ===")
    matched = [m for m in messages if subject_keyword.lower() in m["subject"].lower()]
    # sort by date
    matched.sort(key=lambda x: x["utc_timestamp"])
    for m in matched:
        print(f"\n--- MSG [{m['id']}] Date: {m['utc_timestamp']} | From: {m['from']} | To: {m['to']}")
        print(f"Subject: {m['subject']}")
        print(m['body'].strip())

full_thread("Product Registration")
full_thread("AI concept")
full_thread("Trip canceled")
full_thread("Norsyazana")
full_thread("GPM Scenarios")
