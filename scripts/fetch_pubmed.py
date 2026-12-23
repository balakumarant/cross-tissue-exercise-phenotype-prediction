import urllib.request
import json
import xml.etree.ElementTree as ET
import sys

sys.stdout.reconfigure(encoding='utf-8')

pmids = ['36774413', '37988600', '27358493']

for pmid in pmids:
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    print(f"Fetching summary for PMID {pmid}...")
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            res = data['result'][pmid]
            print(f"PMID: {pmid}")
            print(f"  Title: {res.get('title')}")
            print(f"  Source: {res.get('source')} ({res.get('pubdate')})")
            print(f"  DOI: {res.get('articleids')}")
    except Exception as e:
        print(f"Error: {e}")
