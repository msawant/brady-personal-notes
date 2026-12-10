import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]

interesting_subjects = [
    "Buyer/Planner representative on Clutch",
    "Product Registration",
    "Request for screen shot pertaining to the AI concept with Product ID label",
    "Trip canceled",
    "Norsyazana Binti Nurdin",
    "Kamith Mirissage",
    "Next Gen SW Roadmap Review",
    "mabruk-sheikh-resume",
    "SKM Ticket received",
    "R. Pinney - Weekly Executive Summary FY27",
    "GPM Scenarios",
    "Intelligence URL Generator",
    "Fabric Activator",
    "PDC/Opintel Review"
]

for m in messages:
    match = any(term.lower() in m["subject"].lower() for term in interesting_subjects)
    if match:
        print("="*80)
        print(f"ID: {m['id']} | Date: {m['utc_timestamp']} | From: {m['from']} | To: {m['to']}")
        print(f"Subject: {m['subject']}")
        print("--- BODY ---")
        print(m['body'].strip()[:2000])
        print("\n")

