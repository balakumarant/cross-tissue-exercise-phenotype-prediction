import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

print("tmeta PID preview (first 10):", tmeta['PID'].head(10).tolist())
print("tmeta BID preview (first 10):", tmeta['BID'].head(10).tolist())
print("tmeta viallabel preview (first 10):", tmeta['viallabel'].head(10).tolist())

print("\npheno pid preview (first 10):", pheno['pid'].head(10).tolist())
print("pheno bid preview (first 10):", pheno['bid'].head(10).tolist())
print("pheno viallabel preview (first 10):", pheno['viallabel'].head(10).tolist())

# Check overlap of BID
t_bids = set(tmeta['BID'].astype(str))
p_bids = set(pheno['bid'].astype(str))
print("\nBID overlap:", len(t_bids.intersection(p_bids)), "out of", len(t_bids))

# Check overlap of viallabel
t_vials = set(tmeta['viallabel'].astype(str))
p_vials = set(pheno['viallabel'].astype(str))
print("viallabel overlap:", len(t_vials.intersection(p_vials)), "out of", len(t_vials))

# Check overlap of PID
t_pids = set(tmeta['PID'].astype(str))
p_pids = set(pheno['pid'].astype(str))
print("PID overlap:", len(t_pids.intersection(p_pids)), "out of", len(t_pids))
