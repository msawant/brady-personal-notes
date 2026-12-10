import json

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_raw_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages_24h = [m for m in data['messages'] if m['is_last_24h']]

target_indices = [
    3, 4, 6, 7, 10, 11, 14, 15, 16, 17, 18, 19, 20, 21,
    29, 30, 31, 32, 33, 36, 37, 40, 41, 42, 44, 45, 46, 47
]

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_deep_dive.txt", "w", encoding="utf-8") as out:
    for idx, m in enumerate(messages_24h):
        # 1-based index
        if (idx + 1) in target_indices:
            out.write(f"=== [{idx+1}] ID: {m['id']} | Thread: {m['threadId']} ===\n")
            out.write(f"Date: {m['date']}\n")
            out.write(f"From: {m['from']}\n")
            out.write(f"To: {m['to']}\n")
            out.write(f"Subject: {m['subject']}\n")
            out.write(f"Body:\n{m['body']}\n")
            out.write("="*80 + "\n\n")

print("Written nov18_deep_dive.txt")
