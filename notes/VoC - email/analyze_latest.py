import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

msgs = [m for m in data["messages"] if m.get("is_last_24h")]
print(f"Total last 24h messages: {len(msgs)}")

threads = {}
for m in msgs:
    th = m.get("threadId")
    threads.setdefault(th, []).append(m)

print(f"Distinct threads in last 24h: {len(threads)}")
for th, tmsgs in sorted(threads.items(), key=lambda x: max(m["utc_timestamp"] for m in x[1]), reverse=True):
    latest = max(tmsgs, key=lambda m: m["utc_timestamp"])
    print(f"Thread {th} ({len(tmsgs)} msgs) | Latest: {latest['utc_timestamp']} | From: {latest['from']} | Subject: {latest['subject']}")
