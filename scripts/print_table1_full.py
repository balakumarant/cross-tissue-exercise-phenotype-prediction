from bs4 import BeautifulSoup
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("data/aagmex/PMC4880154.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

table1 = soup.find('table')
for row in table1.find_all('tr'):
    cells = [c.get_text().strip().replace('\n', ' ') for c in row.find_all(['th', 'td'])]
    print(" | ".join(cells))
