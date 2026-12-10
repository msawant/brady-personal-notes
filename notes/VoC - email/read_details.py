import json

with open("inspected_docs.json", "r", encoding="utf-8") as f:
    docs = json.load(f)

for d in docs:
    print(f"=== DOC: {d['title']} ({d['id']}) ===")
    if d['title'].startswith("Material Adds"):
        print(d['text'][:2500])
        print("\n" + "="*40 + "\n")

with open("drive_recent_files.json", "r", encoding="utf-8") as f:
    drive_files = json.load(f)

print(f"=== RECENT DRIVE FILES ({len(drive_files)}) ===")
for df in drive_files:
    print(f"- {df.get('name')} | {df.get('mimeType')} | Modified: {df.get('modifiedTime')} | Link: {df.get('webViewLink')}")

