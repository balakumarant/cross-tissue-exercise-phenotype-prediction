import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=32832973&retmode=json"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        res = data['result']['32832973']
        print("PMID 32832973:")
        print("  Title:", res.get('title'))
        print("  Source:", res.get('source'), res.get('pubdate'))
        print("  ArticleIDs:", res.get('articleids'))
except Exception as e:
    print("Error:", e)
