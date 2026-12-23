from bs4 import BeautifulSoup
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

with open("data/aagmex/PMC4880154.html", "r", encoding="utf-8") as f:
    text = f.read()

soup = BeautifulSoup(text, 'html.parser')
plain_text = soup.get_text()

matches = re.findall(r'([^.\n]*?Supplemental Table[^.\n]*?\.)', plain_text)
print(f"Supplemental Table mentions: {len(matches)}")
for m in set(matches):
    print("  ->", m.strip())

# Check for data repository, accession, sharing
matches_data = re.findall(r'([^.\n]*?(?:accession|repository|GEO|dbGaP|available upon|request|deposition)[^.\n]*?\.)', plain_text, re.IGNORECASE)
print(f"\nData sharing/accession mentions: {len(matches_data)}")
for m in set(matches_data):
    print("  ->", m.strip())
