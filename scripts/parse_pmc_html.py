from bs4 import BeautifulSoup
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("data/aagmex/PMC4880154.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

print("Title:", soup.title.string if soup.title else "No title")

# Tables
tables = soup.find_all('div', class_=re.compile(r'table', re.I))
print(f"Tables found: {len(tables)}")
for i, t in enumerate(soup.find_all('table')):
    caption = t.find_previous(['caption', 'strong', 'h3', 'h4', 'div'])
    cap_text = caption.get_text().strip() if caption else f"Table {i+1}"
    print(f"\n--- HTML TABLE {i+1}: {cap_text[:80]} ---")
    rows = t.find_all('tr')
    for r in rows[:15]:
        cells = [c.get_text().strip().replace('\n', ' ') for c in r.find_all(['th', 'td'])]
        print("  | " + " | ".join(cells[:6]) + " |")

# Look for Data Availability or Data Access or Acknowledgements
for section in soup.find_all(['section', 'div']):
    sec_id = section.get('id', '')
    h = section.find(['h2', 'h3', 'h4'])
    h_text = h.get_text().strip() if h else ''
    if any(k in h_text.lower() for k in ['data', 'availability', 'access', 'suppl', 'outcome', 'measure', 'subject', 'participant']):
        print(f"\nSection: {h_text} (id: {sec_id})")
        print(section.get_text().strip()[:400])
        print("...")
