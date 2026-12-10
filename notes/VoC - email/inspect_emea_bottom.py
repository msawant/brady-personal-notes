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

emea_sheet_id = "1_mKyP5DDUEFMFQJxWQmCNPHBjsrJoPOrWIE6egkHtdw"

res = run_gws(["sheets", "spreadsheets", "values", "get", "--params", json.dumps({
    "spreadsheetId": emea_sheet_id,
    "range": "'EMEA PWID Tracker'!A80:M120"
})])
if res and "values" in res:
    print(f"Rows 80-120: {len(res['values'])}")
    for r in res["values"][-15:]:
        print(r[:8])
else:
    print("None or empty")
