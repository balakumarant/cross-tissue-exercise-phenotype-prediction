import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://raw.githubusercontent.com/MoTrPAC/MotrpacRatTraining6moData/main/R/data.R"
print("Fetching data.R...")
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        content = resp.read().decode('utf-8')
        with open("data/aagmex/data.R", "w", encoding="utf-8") as f:
            f.write(content)
        print("Saved data.R:", len(content))
        
        # Search for PHENO documentation
        lines = content.splitlines()
        in_pheno = False
        pheno_lines = []
        for l in lines:
            if '"PHENO"' in l:
                in_pheno = True
            if in_pheno:
                pheno_lines.append(l)
                if len(pheno_lines) > 150:
                    break
        print("\nPHENO Doc lines:")
        for pl in pheno_lines[:60]:
            print(pl)
except Exception as e:
    print("Error:", e)
