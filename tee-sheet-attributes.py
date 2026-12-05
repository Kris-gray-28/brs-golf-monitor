from bs4 import BeautifulSoup

with open("tee_sheet.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

tee_sheet = soup.find("tee-sheet")

if tee_sheet:
    print(tee_sheet.prettify())
else:
    print("No tee-sheet tag found")