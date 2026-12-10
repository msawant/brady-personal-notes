import subprocess
import json

def run_gws(args):
    cmd = ["gws"] + args
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        return None
    try:
        output = result.stdout
        first_brace = output.find('{')
        if first_brace != -1:
            output = output[first_brace:]
        return json.loads(output)
    except Exception:
        return None

# Find the sheet ID from inspected_sheets.json or nov17_raw_data.json
with open("nov17_raw_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

emea_sheet_id = None
for s in data.get("sheets", []):
    if "EMEA" in s.get("title", ""):
        emea_sheet_id = s["id"]
        print(f"Found EMEA sheet: {s['title']} ({emea_sheet_id})")
        print(f"Tabs: {s.get('sheets', [])}")

if emea_sheet_id:
    # Get values from EMEA PWID Tracker
    res = run_gws(["sheets", "spreadsheets", "values", "get", "--params", json.dumps({
        "spreadsheetId": emea_sheet_id,
        "range": "'EMEA PWID Tracker'!A1:M25"
    })])
    if res and "values" in res:
        print("\n=== EMEA PWID Tracker Top Rows ===")
        for r in res["values"][:15]:
            print(r[:8])
    else:
        print("Could not get EMEA PWID Tracker values")
