import urllib.request
from bs4 import BeautifulSoup
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://motrpac.github.io/MotrpacRatTraining6moData/reference/PHENO.html"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        print("Title:", soup.title.string)
        # Find description, format, details
        for section in soup.find_all('div', class_='ref-description'):
            print("Description:", section.get_text().strip())
        for section in soup.find_all('div', class_='ref-section'):
            h = section.find(['h2', 'h3'])
            h_text = h.get_text().strip() if h else "Section"
            print(f"\n--- {h_text} ---")
            print(section.get_text().strip()[:1000])
except Exception as e:
    print("Error:", e)
