import urllib.request
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95676&targ=self&form=text&view=full"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        text = resp.read().decode('utf-8', errors='ignore')
        with open("data/aagmex/GSE95676_full.txt", "w", encoding="utf-8") as f:
            f.write(text)
        print("Saved GSE95676_full.txt:", len(text))
        for line in text.splitlines()[:25]:
            print(line)
except Exception as e:
    print("Error:", e)
