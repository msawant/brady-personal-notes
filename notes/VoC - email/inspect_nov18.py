import json
import os

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_raw_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Total messages: {len(data['messages'])}")
messages_24h = [m for m in data['messages'] if m['is_last_24h']]
print(f"Messages in 24h: {len(messages_24h)}")

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_messages_summary.txt", "w", encoding="utf-8") as out:
    out.write(f"=== 24H MESSAGES ({len(messages_24h)}) ===\n\n")
    for idx, m in enumerate(messages_24h):
        out.write(f"[{idx+1}] ID: {m['id']} | Thread: {m['threadId']}\n")
        out.write(f"Date: {m['date']} ({m['utc_timestamp']})\n")
        out.write(f"From: {m['from']}\n")
        out.write(f"To: {m['to']}\n")
        out.write(f"Subject: {m['subject']}\n")
        out.write(f"Snippet: {m['snippet']}\n")
        out.write(f"Body Preview: {m['body'][:500]}...\n")
        out.write("-" * 80 + "\n\n")

print("Written nov18_messages_summary.txt")

with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_docs_summary.txt", "w", encoding="utf-8") as out:
    out.write(f"=== DOCS ({len(data['docs'])}) ===\n\n")
    for d in data['docs']:
        out.write(f"Doc ID: {d['id']}\n")
        out.write(f"Title: {d['title']}\n")
        out.write(f"Content Length: {len(d['text'])}\n")
        out.write(f"Content:\n{d['text'][:4000]}\n")
        out.write("=" * 80 + "\n\n")

print("Written nov18_docs_summary.txt")
