import subprocess
import json
import os
import sys
import re
from datetime import datetime, timezone, timedelta

def run_gws(args):
    cmd = ["gws"] + args
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        print(f"Error running {' '.join(cmd[:4])}...: {result.stderr[:200]}", file=sys.stderr)
        return None
    try:
        output = result.stdout
        first_brace = output.find('{')
        if first_brace != -1:
            output = output[first_brace:]
        return json.loads(output)
    except Exception as e:
        print(f"Failed to parse JSON: {e}", file=sys.stderr)
        return None

def extract_body(payload):
    text = ""
    if payload.get("body", {}).get("data"):
        try:
            import base64
            data_str = payload["body"]["data"].replace('-', '+').replace('_', '/')
            while len(data_str) % 4 != 0:
                data_str += '='
            text += base64.b64decode(data_str).decode('utf-8', errors='ignore')
        except Exception:
            pass
    if "parts" in payload:
        for part in payload["parts"]:
            if part.get("mimeType") == "text/plain" and part.get("body", {}).get("data"):
                try:
                    import base64
                    data_str = part["body"]["data"].replace('-', '+').replace('_', '/')
                    while len(data_str) % 4 != 0:
                        data_str += '='
                    text += "\n" + base64.b64decode(data_str).decode('utf-8', errors='ignore')
                except Exception:
                    pass
            elif "parts" in part:
                text += "\n" + extract_body(part)
    return text

def extract_doc_text(doc_obj):
    text = []
    body = doc_obj.get("body", {})
    content = body.get("content", [])
    for elem in content:
        p = elem.get("paragraph")
        if p:
            for p_elem in p.get("elements", []):
                tr = p_elem.get("textRun")
                if tr and "content" in tr:
                    text.append(tr["content"])
        tbl = elem.get("table")
        if tbl:
            for row in tbl.get("tableRows", []):
                row_cells = []
                for cell in row.get("tableCells", []):
                    c_text = []
                    for c_elem in cell.get("content", []):
                        cp = c_elem.get("paragraph")
                        if cp:
                            for c_pelem in cp.get("elements", []):
                                ctr = c_pelem.get("textRun")
                                if ctr and "content" in ctr:
                                    c_text.append(ctr["content"].strip())
                    row_cells.append(" ".join(c_text))
                text.append(" | ".join(row_cells) + "\n")
    return "".join(text)

now = datetime.now(timezone.utc)
cutoff_24h = now - timedelta(hours=24)
cutoff_72h = now - timedelta(hours=72)

print(f"Starting workspace fetch at UTC: {now.isoformat()}")

# 1. Fetch messages
params = json.dumps({"userId": "me", "q": "newer_than:4d", "maxResults": 100})
res = run_gws(["gmail", "users", "messages", "list", "--params", params])
messages_list = res.get("messages", []) if res else []

doc_ids = set()
sheet_ids = set()
all_messages = []
msg_summary_list = []

print(f"Processing {len(messages_list)} messages...")
for idx, m in enumerate(messages_list):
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
    snippet = msg_data.get("snippet", "")
    
    body_text = extract_body(msg_data.get("payload", {}))
    full_text = f"{snippet}\n{body_text}"
    
    # Doc and Sheet regex
    for d_match in re.findall(r"docs\.google\.com/document/d/([a-zA-Z0-9_-]{20,})", full_text):
        doc_ids.add(d_match)
    for s_match in re.findall(r"docs\.google\.com/spreadsheets/d/([a-zA-Z0-9_-]{20,})", full_text):
        sheet_ids.add(s_match)
        
    is_24h = msg_dt >= cutoff_24h
    is_weekend = msg_dt >= cutoff_72h
    
    item = {
        "id": m_id,
        "threadId": msg_data.get("threadId"),
        "subject": subject,
        "from": from_addr,
        "to": to_addr,
        "date": date_hdr,
        "utc_timestamp": msg_dt.isoformat(),
        "is_last_24h": is_24h,
        "is_weekend": is_weekend,
        "labels": labels,
        "snippet": snippet,
        "body": body_text
    }
    all_messages.append(item)
    msg_summary_list.append({
        "id": m_id,
        "threadId": msg_data.get("threadId"),
        "subject": subject,
        "from": from_addr,
        "to": to_addr,
        "date": date_hdr,
        "utc_timestamp": msg_dt.isoformat(),
        "is_last_24h": is_24h,
        "labels": labels,
        "snippet": snippet
    })

print(f"Processed {len(all_messages)} messages. In last 24h: {sum(1 for m in all_messages if m['is_last_24h'])}")

# 2. Query Google Drive
print("Querying Drive for recent files...")
drive_cutoff = (now - timedelta(days=3)).strftime("%Y-%m-%dT%H:%M:%SZ")
drive_params = json.dumps({
    "q": f"modifiedTime > '{drive_cutoff}' or createdTime > '{drive_cutoff}'",
    "pageSize": 50,
    "fields": "files(id, name, mimeType, description, webViewLink, modifiedTime, createdTime)"
})
drive_res = run_gws(["drive", "files", "list", "--params", drive_params])
drive_files = drive_res.get("files", []) if drive_res else []
print(f"Found {len(drive_files)} Drive files modified/created since {drive_cutoff}.")

for f in drive_files:
    if f.get("mimeType") == "application/vnd.google-apps.document":
        doc_ids.add(f["id"])
    elif f.get("mimeType") == "application/vnd.google-apps.spreadsheet":
        sheet_ids.add(f["id"])

# 3. Inspect Docs
print(f"Inspecting {len(doc_ids)} Docs...")
docs_data = []
for d_id in doc_ids:
    doc_res = run_gws(["docs", "documents", "get", "--params", json.dumps({"documentId": d_id})])
    if doc_res and "title" in doc_res:
        doc_text = extract_doc_text(doc_res)
        docs_data.append({
            "id": d_id,
            "title": doc_res.get("title"),
            "text": doc_text
        })
        print(f"  Doc retrieved: {doc_res.get('title')} ({len(doc_text)} chars)")
    else:
        print(f"  Could not access Doc: {d_id}")

# 4. Inspect Sheets
print(f"Inspecting {len(sheet_ids)} Sheets...")
sheets_data = []
for s_id in sheet_ids:
    sheet_res = run_gws(["sheets", "spreadsheets", "get", "--params", json.dumps({"spreadsheetId": s_id})])
    if sheet_res and "properties" in sheet_res:
        title = sheet_res.get("properties", {}).get("title")
        sheet_tabs = [s.get("properties", {}).get("title") for s in sheet_res.get("sheets", [])]
        sheets_data.append({
            "id": s_id,
            "title": title,
            "sheets": sheet_tabs
        })
        print(f"  Sheet retrieved: {title} (Tabs: {sheet_tabs})")
    else:
        print(f"  Could not access Sheet: {s_id}")

out_dir = r"G:\My Drive\Personal Notes\notes\VoC - email"
with open(os.path.join(out_dir, "workspace_raw_data_latest.json"), "w", encoding="utf-8") as f:
    json.dump({
        "fetch_timestamp": now.isoformat(),
        "messages": all_messages,
        "drive_files": drive_files
    }, f, indent=2)

with open(os.path.join(out_dir, "debug_messages_summary.json"), "w", encoding="utf-8") as f:
    json.dump(msg_summary_list, f, indent=2)

with open(os.path.join(out_dir, "drive_recent_files.json"), "w", encoding="utf-8") as f:
    json.dump(drive_files, f, indent=2)

with open(os.path.join(out_dir, "inspected_docs.json"), "w", encoding="utf-8") as f:
    json.dump(docs_data, f, indent=2)

with open(os.path.join(out_dir, "inspected_sheets.json"), "w", encoding="utf-8") as f:
    json.dump(sheets_data, f, indent=2)

print("DATA FETCH AND INSPECTION COMPLETE!")
