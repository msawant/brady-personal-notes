import subprocess
import json
import os
import sys
from datetime import datetime, timezone, timedelta

def run_gws(args):
    cmd = ["gws"] + args
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        print(f"Error running {' '.join(cmd)}: {result.stderr}", file=sys.stderr)
        return None
    try:
        # Strip any leading log messages like "Using keyring backend: keyring"
        output = result.stdout
        first_brace = output.find('{')
        if first_brace != -1:
            output = output[first_brace:]
        return json.loads(output)
    except Exception as e:
        print(f"Failed to parse JSON from output: {e}\nRaw output: {result.stdout[:200]}", file=sys.stderr)
        return None

now = datetime.now(timezone.utc)
cutoff_24h = now - timedelta(hours=24)
cutoff_4d = now - timedelta(days=4)

print(f"Current UTC time: {now.isoformat()}")
print(f"24h cutoff: {cutoff_24h.isoformat()}")

# 1. Fetch message list for newer_than:4d
params = json.dumps({"userId": "me", "q": "newer_than:4d", "maxResults": 100})
res = run_gws(["gmail", "users", "messages", "list", "--params", params])

if not res or "messages" not in res:
    print("No messages found or failed to list messages.")
    sys.exit(0)

print(f"Found {len(res['messages'])} messages in the last 4 days.")

messages = []
for idx, m in enumerate(res["messages"]):
    m_id = m["id"]
    get_params = json.dumps({"userId": "me", "id": m_id, "format": "full"})
    msg_data = run_gws(["gmail", "users", "messages", "get", "--params", get_params])
    if not msg_data:
        continue
    
    internal_date_ms = int(msg_data.get("internalDate", 0))
    msg_dt = datetime.fromtimestamp(internal_date_ms / 1000.0, tz=timezone.utc)
    
    headers = {}
    for h in msg_data.get("payload", {}).get("headers", []):
        headers[h["name"].lower()] = h["value"]
        
    subject = headers.get("subject", "(No Subject)")
    from_addr = headers.get("from", "")
    to_addr = headers.get("to", "")
    date_hdr = headers.get("date", "")
    labels = msg_data.get("labelIds", [])
    
    is_last_24h = msg_dt >= cutoff_24h
    print(f"[{idx+1}/{len(res['messages'])}] {'[24H] ' if is_last_24h else '      '}{msg_dt.strftime('%Y-%m-%d %H:%M UTC')} | {subject[:60]} | From: {from_addr[:40]}")
