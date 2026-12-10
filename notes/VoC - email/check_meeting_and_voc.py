import json

with open("inspected_docs.json", "r", encoding="utf-8") as f:
    docs = json.load(f)

for d in docs:
    if "Material Adds" in d["title"]:
        print("=== MATERIAL ADDS WEEKLY MEETING FULL TEXT ===")
        print(d["text"])

for d in docs:
    if "mabruk-sheikh-resume" in d["title"]:
        print("=== MABRUK SHEIKH RESUME ===")
        print(d["text"][:1000])

