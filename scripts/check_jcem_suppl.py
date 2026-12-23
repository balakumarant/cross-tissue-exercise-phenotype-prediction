import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://academic.oup.com/jcem/article/109/5/e1363/7439881"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Loaded {len(html)} bytes from JCEM")
        suppls = re.findall(r'href="([^"]*(?:suppl|supplementary|xlsx|docx|pdf)[^"]*)"', html, re.IGNORECASE)
        print("JCEM suppls:", set(suppls[:20]))
except Exception as e:
    print("Error:", e)
