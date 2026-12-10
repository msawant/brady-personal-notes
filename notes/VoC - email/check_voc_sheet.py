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

res = run_gws(["sheets", "spreadsheets", "values", "get", "--params", json.dumps({
    "spreadsheetId": "1sQjhlaED-OdsvZtF5EwhS3j3UJS2h4gXaI4F8PxM0U8",
    "range": "Sheet1!A1:Z50"
})])

if res and "values" in res:
    rows = res["values"]
    print(f"Total rows in VoC Repository: {len(rows)}")
    for i, r in enumerate(rows[:20]):
        print(f"Row {i}: {r}")
else:
    print("Could not get sheet values or empty")
