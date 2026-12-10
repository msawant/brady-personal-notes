import json

with open("nov17_raw_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data.get("messages", [])

def print_msg(msg_id):
    for m in messages:
        if m["id"] == msg_id:
            print(f"=== MSG: {m['subject']} ({m['id']}) ===")
            print(f"From: {m['from']}")
            print(f"To: {m['to']}")
            print(f"Date: {m['date']}")
            print(f"Body:\n{m['body']}\n{'-'*60}")

# Technical support case
print_msg("1a1ea06e63165302")
print_msg("1a1e9f3491ae34d6")

# Asia trip follow-ups
print_msg("1a1e8fe5df563203")
print_msg("1a1e4e7f820b13f6")

# Hal Free
print_msg("1a1e77891017b7b7")
print_msg("1a1e56aa95646325")
print_msg("1a1e71171b3e09f2")

# Molex
print_msg("1a1e63fe87cda690")

# Corning Reynosa
print_msg("1a1e76f3e93f5e7f")

# BWS CLI Prototype
print_msg("1a1e9c0f9f531871")
