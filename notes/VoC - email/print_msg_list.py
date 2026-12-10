with open(r"G:\My Drive\Personal Notes\notes\VoC - email\nov18_messages_summary.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

for line in lines:
    if line.startswith("[") or line.startswith("Date:") or line.startswith("From:") or line.startswith("Subject:"):
        print(line.strip())
