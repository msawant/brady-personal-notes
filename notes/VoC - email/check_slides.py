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

res = run_gws(["slides", "presentations", "get", "--params", json.dumps({
    "presentationId": "1WwxUmK8dti1qQJaZ2zDQv2bbs3idtay4NZ6i88GrqBw"
})])

if res and "slides" in res:
    print(f"Title: {res.get('title')}")
    print(f"Total slides: {len(res['slides'])}")
    for i, s in enumerate(res['slides']):
        slide_text = []
        for pe in s.get("pageElements", []):
            shape = pe.get("shape", {})
            text = shape.get("text", {})
            for te in text.get("textElements", []):
                tr = te.get("textRun", {})
                if "content" in tr:
                    slide_text.append(tr["content"].strip())
        content = " ".join([t for t in slide_text if t])
        if content:
            print(f"Slide {i+1}: {content[:200]}")
else:
    print("Could not get presentation")

