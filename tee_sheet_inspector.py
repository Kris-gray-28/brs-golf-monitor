with open("tee_sheet.html", "r", encoding="utf-8") as f:
    html = f.read()

search_terms = [
    "fetch(",
    "axios",
    "/api/",
    "xmlhttprequest",
    "tee-sheet",
    "booking",
    "reservation",
    "calendar",
    "timeslot",
    "__INITIAL_STATE__",
    "api/"
]

for term in search_terms:
    print("\n" + "="*50)
    print(term)
    print("="*50)

    idx = html.lower().find(term.lower())

    if idx >= 0:
        start = max(0, idx - 500)
        end = min(len(html), idx + 1500)

        print(html[start:end])
    else:
        print("NOT FOUND")