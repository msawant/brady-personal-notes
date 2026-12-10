import json

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_raw_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages_24h = [m for m in data['messages'] if m['is_last_24h']]

target_indices = [1, 2, 8, 9, 12, 13, 22, 23, 24, 25, 26, 27, 28, 34, 35, 38, 39, 43, 48, 49]

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_other_msgs.txt", "w", encoding="utf-8") as out:
    for idx, m in enumerate(messages_24h):
        if (idx + 1) in target_indices:
            out.write(f"=== [{idx+1}] ID: {m['id']} | Thread: {m['threadId']} ===\n")
            out.write(f"Date: {m['date']}\n")
            out.write(f"From: {m['from']}\n")
            out.write(f"To: {m['to']}\n")
            out.write(f"Subject: {m['subject']}\n")
            out.write(f"Snippet: {m['snippet']}\n")
            out.write(f"Body:\n{m['body'][:1500]}\n")
            out.write("="*80 + "\n\n")

print("Written nov18_other_msgs.txt")
