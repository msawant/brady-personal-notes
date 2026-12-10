import json
import os

with open("nov17_raw_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"=== FETCH SUMMARY ===")
print(f"Timestamp: {data.get('fetch_timestamp')}")
print(f"Total messages: {len(data.get('messages', []))}")
msgs_24h = [m for m in data.get('messages', []) if m.get('is_last_24h')]
print(f"Messages last 24h: {len(msgs_24h)}")

print("\n=== LAST 24H MESSAGES ===")
for i, m in enumerate(msgs_24h):
    print(f"[{i+1}] ID: {m['id']} | Date: {m['date']} | From: {m['from'][:40]} | Subject: {m['subject']}")
    print(f"    Snippet: {m['snippet'][:120]}")

print("\n=== DOCS INSPECTION ===")
for d in data.get("docs", []):
    print(f"\n--- DOC: {d['title']} ({d['id']}) ---")
    print(d['text'][:1500])
    if len(d['text']) > 1500:
        print(f"\n... [Remaining {len(d['text'])-1500} chars] ...\n")
        print(d['text'][1500:3000])

print("\n=== PRESENTATIONS INSPECTION ===")
for p in data.get("presentations", []):
    print(f"\n--- PRESENTATION: {p['title']} ({p['id']}) ---")
    for s in p.get("slides_content", []):
        print(f"  {s}")
