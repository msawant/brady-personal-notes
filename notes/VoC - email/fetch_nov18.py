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
            mime = part.get("mimeType", "")
            if mime == "text/plain" and part.get("body", {}).get("data"):
                try:
                    import base64
                    data_str = part["body"]["data"].replace('-', '+').replace('_', '/')
                    while len(data_str) % 4 != 0:
                        data_str += '='
                    text += "\n" + base64.b64decode(data_str).decode('utf-8', errors='ignore')
                except Exception:
                    pass
            elif mime == "text/html" and not text and part.get("body", {}).get("data"):
                try:
                    import base64
                    data_str = part["body"]["data"].replace('-', '+').replace('_', '/')
                    while len(data_str) % 4 != 0:
                        data_str += '='
                    raw_html = base64.b64decode(data_str).decode('utf-8', errors='ignore')
                    clean_text = re.sub(r'<[^>]+>', ' ', raw_html)
                    text += "\n" + clean_text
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
cutoff_48h = now - timedelta(hours=48)

print(f"Starting Nov 18 workspace fetch at UTC: {now.isoformat()}")
print(f"24h cutoff: {cutoff_24h.isoformat()}")

# 1. Fetch Gmail messages with pagination
all_msg_stubs = []
page_token = None
while True:
    params_dict = {"userId": "me", "q": "newer_than:2d", "maxResults": 100}
    if page_token:
        params_dict["pageToken"] = page_token
    res = run_gws(["gmail", "users", "messages", "list", "--params", json.dumps(params_dict)])
    if not res:
        break
    msgs = res.get("messages", [])
    all_msg_stubs.extend(msgs)
    page_token = res.get("nextPageToken")
    if not page_token:
        break

print(f"Found {len(all_msg_stubs)} message stubs in Gmail newer_than:2d")

doc_ids = set()
sheet_ids = set()
presentation_ids = set()
all_messages = []

for idx, m in enumerate(all_msg_stubs):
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
    
    for d_match in re.findall(r"docs\.google\.com/document/d/([a-zA-Z0-9_-]{20,})", full_text):
        doc_ids.add(d_match)
    for s_match in re.findall(r"docs\.google\.com/spreadsheets/d/([a-zA-Z0-9_-]{20,})", full_text):
        sheet_ids.add(s_match)
    for p_match in re.findall(r"docs\.google\.com/presentation/d/([a-zA-Z0-9_-]{20,})", full_text):
        presentation_ids.add(p_match)
        
    is_24h = msg_dt >= cutoff_24h
    
    item = {
        "id": m_id,
        "threadId": msg_data.get("threadId"),
        "subject": subject,
        "from": from_addr,
        "to": to_addr,
        "date": date_hdr,
        "utc_timestamp": msg_dt.isoformat(),
        "is_last_24h": is_24h,
        "labels": labels,
        "snippet": snippet,
        "body": body_text
    }
    all_messages.append(item)

count_24h = sum(1 for m in all_messages if m['is_last_24h'])
print(f"Retrieved {len(all_messages)} messages total. Exactly in last 24h: {count_24h}")

# 2. Query Google Drive
print("Querying Drive for recent files...")
drive_cutoff = (now - timedelta(hours=36)).strftime("%Y-%m-%dT%H:%M:%SZ")
drive_params = json.dumps({
    "q": f"modifiedTime > '{drive_cutoff}' or createdTime > '{drive_cutoff}'",
    "pageSize": 50,
    "fields": "files(id, name, mimeType, description, webViewLink, modifiedTime, createdTime)"
})
drive_res = run_gws(["drive", "files", "list", "--params", drive_params])
drive_files = drive_res.get("files", []) if drive_res else []
print(f"Found {len(drive_files)} Drive files modified/created since {drive_cutoff}.")

for f in drive_files:
    mtype = f.get("mimeType", "")
    fid = f["id"]
    if mtype == "application/vnd.google-apps.document":
        doc_ids.add(fid)
    elif mtype == "application/vnd.google-apps.spreadsheet":
        sheet_ids.add(fid)
    elif mtype == "application/vnd.google-apps.presentation":
        presentation_ids.add(fid)

# 3. Query Calendar for recent/upcoming meetings
print("Querying Calendar events...")
time_min = (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")
time_max = (now + timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")
cal_params = json.dumps({
    "calendarId": "primary",
    "timeMin": time_min,
    "timeMax": time_max,
    "singleEvents": True,
    "orderBy": "startTime"
})
cal_res = run_gws(["calendar", "events", "list", "--params", cal_params])
cal_events = cal_res.get("items", []) if cal_res else []
print(f"Found {len(cal_events)} Calendar events in window.")

# Extract docs from calendar event descriptions/attachments
for ev in cal_events:
    desc = ev.get("description", "")
    summary = ev.get("summary", "")
    combined_cal = f"{summary}\n{desc}"
    for d_match in re.findall(r"docs\.google\.com/document/d/([a-zA-Z0-9_-]{20,})", combined_cal):
        doc_ids.add(d_match)
    for s_match in re.findall(r"docs\.google\.com/spreadsheets/d/([a-zA-Z0-9_-]{20,})", combined_cal):
        sheet_ids.add(s_match)
    for p_match in re.findall(r"docs\.google\.com/presentation/d/([a-zA-Z0-9_-]{20,})", combined_cal):
        presentation_ids.add(p_match)
    for att in ev.get("attachments", []):
        file_url = att.get("fileUrl", "")
        for d_match in re.findall(r"docs\.google\.com/document/d/([a-zA-Z0-9_-]{20,})", file_url):
            doc_ids.add(d_match)
        for s_match in re.findall(r"docs\.google\.com/spreadsheets/d/([a-zA-Z0-9_-]{20,})", file_url):
            sheet_ids.add(s_match)
        for p_match in re.findall(r"docs\.google\.com/presentation/d/([a-zA-Z0-9_-]{20,})", file_url):
            presentation_ids.add(p_match)

# 4. Inspect Docs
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
        print(f"  Doc: {doc_res.get('title')} ({len(doc_text)} chars)")
    else:
        print(f"  Could not access Doc: {d_id}")

# 5. Inspect Sheets
print(f"Inspecting {len(sheet_ids)} Sheets...")
sheets_data = []
for s_id in sheet_ids:
    sheet_res = run_gws(["sheets", "spreadsheets", "get", "--params", json.dumps({"spreadsheetId": s_id})])
    if sheet_res and "properties" in sheet_res:
        title = sheet_res.get("properties", {}).get("title")
        sheet_tabs = [s.get("properties", {}).get("title") for s in sheet_res.get("sheets", [])]
        
        # Also grab values from first tab or key tabs if small
        tabs_preview = {}
        for tab_name in sheet_tabs[:3]:
            try:
                val_params = json.dumps({"spreadsheetId": s_id, "range": f"'{tab_name}'!A1:Z50"})
                val_res = run_gws(["sheets", "spreadsheets", "values", "get", "--params", val_params])
                if val_res and "values" in val_res:
                    tabs_preview[tab_name] = val_res.get("values")
            except Exception:
                pass

        sheets_data.append({
            "id": s_id,
            "title": title,
            "sheets": sheet_tabs,
            "data_preview": tabs_preview
        })
        print(f"  Sheet: {title} (Tabs: {sheet_tabs})")
    else:
        print(f"  Could not access Sheet: {s_id}")

# 6. Inspect Presentations
print(f"Inspecting {len(presentation_ids)} Presentations...")
pres_data = []
for p_id in presentation_ids:
    p_res = run_gws(["slides", "presentations", "get", "--params", json.dumps({"presentationId": p_id})])
    if p_res and "slides" in p_res:
        title = p_res.get("title")
        slides_text = []
        for i, s in enumerate(p_res.get("slides", [])):
            s_text = []
            for pe in s.get("pageElements", []):
                shape = pe.get("shape", {})
                text_obj = shape.get("text", {})
                for te in text_obj.get("textElements", []):
                    tr = te.get("textRun", {})
                    if "content" in tr:
                        s_text.append(tr["content"].strip())
            joined = " ".join([t for t in s_text if t])
            if joined:
                slides_text.append(f"Slide {i+1}: {joined}")
        pres_data.append({
            "id": p_id,
            "title": title,
            "slides_count": len(p_res.get("slides", [])),
            "slides_content": slides_text
        })
        print(f"  Presentation: {title} ({len(slides_text)} slides with content)")
    else:
        print(f"  Could not access Presentation: {p_id}")

out_dir = r"G:\My Drive\Personal Notes\notes\VoC - email"
output_file = os.path.join(out_dir, "nov18_raw_data.json")
with open(output_file, "w", encoding="utf-8") as f:
    json.dump({
        "fetch_timestamp": now.isoformat(),
        "messages": all_messages,
        "drive_files": drive_files,
        "calendar_events": cal_events,
        "docs": docs_data,
        "sheets": sheets_data,
        "presentations": pres_data
    }, f, indent=2)

print(f"NOV 18 DATA FETCH COMPLETE! Saved to {output_file}")
