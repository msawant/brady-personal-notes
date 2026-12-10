import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]

def print_thread(target_sub):
    print("=" * 80)
    print(f"THREAD: {target_sub}")
    for m in messages:
        if target_sub.lower() in m["subject"].lower():
            print(f"-- Msg ID: {m['id']} | Date: {m['utc_timestamp']} | From: {m['from']}")
            print(f"Subject: {m['subject']}")
            print("Content:")
            print(m['body'].strip())
            print("\n")

print_thread("Buyer/Planner")
print_thread("Product Registration")
print_thread("AI concept")
print_thread("Trip canceled")
print_thread("Norsyazana")
print_thread("GPM Scenarios")
print_thread("Intelligence URL")
print_thread("Fabric Activator")

