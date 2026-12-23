import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Let's search NCBI GEO or Google/PubMed for any mentions of individual Matsuda index in GSE72462 or GSE224310
# Also check if GSE72462 RAW tar has anything other than .CEL files
# In GEO, we saw supplementary files: GSE72462_RAW.tar and GSE224310_RAW.tar.
# Let's check what files are in GSE72462_RAW.tar and GSE224310_RAW.tar
print("Checking filelist.txt for GSE72462...")
url = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE72nnn/GSE72462/suppl/filelist.txt"
try:
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})) as resp:
        print(resp.read().decode('utf-8'))
except Exception as e:
    print("Error:", e)

print("Checking filelist.txt for GSE224310...")
url2 = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE224nnn/GSE224310/suppl/filelist.txt"
try:
    with urllib.request.urlopen(urllib.request.Request(url2, headers={'User-Agent': 'Mozilla/5.0'})) as resp:
        print(resp.read().decode('utf-8'))
except Exception as e:
    print("Error:", e)
