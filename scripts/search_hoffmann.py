import urllib.request
import json
import urllib.parse
import sys

sys.stdout.reconfigure(encoding='utf-8')

query = "Response of Mitochondrial Respiration in Adipose Tissue and Muscle to 8 Weeks of Endurance Exercise Training"
url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(query)}&retmode=json"

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print("Search result:", data['esearchresult'])
        ids = data['esearchresult']['idlist']
        for pmid in ids:
            url2 = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"
            with urllib.request.urlopen(urllib.request.Request(url2, headers={'User-Agent': 'Mozilla/5.0'})) as resp2:
                data2 = json.loads(resp2.read().decode('utf-8'))
                res = data2['result'][pmid]
                print(f"PMID {pmid}: {res.get('title')} - {res.get('source')} - {res.get('articleids')}")
except Exception as e:
    print("Error:", e)
