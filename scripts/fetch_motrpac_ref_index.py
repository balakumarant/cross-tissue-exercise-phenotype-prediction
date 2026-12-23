import urllib.request
from bs4 import BeautifulSoup
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://motrpac.github.io/MotrpacRatTraining6moData/reference/index.html"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8')
        soup = BeautifulSoup(html, 'html.parser')
        print("Reference index title:", soup.title.string)
        for tr in soup.find_all('tr'):
            links = tr.find_all('a')
            tds = tr.find_all('td')
            if links and tds:
                link_text = links[0].get_text().strip()
                desc_text = tds[-1].get_text().strip()
                print(f"  {link_text:30} : {desc_text}")
except Exception as e:
    print("Error:", e)
