import json

with open("workspace_raw_data_latest.json", "r", encoding="utf-8") as f:
    data = json.load(f)

messages = data["messages"]

# Group messages by thread or subject
threads = {}
for m in messages:
    sub = m["subject"]
    clean_sub = sub.replace("Re: ", "").replace("RE: ", "").replace("Fwd: ", "").replace("Manas - Out of office ", "").strip()
    threads.setdefault(clean_sub, []).append(m)

print(f"Total unique threads: {len(threads)}")
for sub, msgs in sorted(threads.items(), key=lambda x: len(x[1]), reverse=True):
    # check latest date
    latest_date = max(m["utc_timestamp"] for m in msgs)
    is_24h = any(m.get("is_last_24h") for m in msgs)
    print(f"[{'24H' if is_24h else 'OLD'}] ({len(msgs)} msgs) {sub} (Latest: {latest_date})")

