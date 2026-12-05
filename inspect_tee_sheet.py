with open("tee_sheet.html", "r", encoding="utf-8") as f:
    html = f.read()

keywords = [
    "tee",
    "time",
    "booking",
    "available",
    "slot",
    "api",
    "json"
]

for keyword in keywords:
    print(f"\n--- {keyword.upper()} ---")

    pos = html.lower().find(keyword)

    if pos != -1:
        start = max(0, pos - 200)
        end = min(len(html), pos + 1000)

        print(html[start:end])
    else:
        print("not found")