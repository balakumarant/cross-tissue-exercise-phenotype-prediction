import pandas as pd
import numpy as np
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Load PHENO and TRNSCRPT_META
pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

print("=" * 80)
print(f"TRNSCRPT_META: {tmeta.shape[0]} rows, {tmeta.shape[1]} columns")
print(f"Unique PIDs in TRNSCRPT_META: {tmeta['PID'].nunique()}")
print(f"Unique BIDs in TRNSCRPT_META: {tmeta['BID'].nunique()}")
print("Tissues in TRNSCRPT_META:")
print(tmeta['Tissue'].value_counts())

print("\n" + "=" * 80)
print(f"PHENO: {pheno.shape[0]} rows, {pheno.shape[1]} columns")
print(f"Unique PIDs in PHENO: {pheno['pid'].nunique()}")
print(f"Unique BIDs in PHENO: {pheno['bid'].nunique()}")

# Standardize PID column name
tmeta['pid'] = tmeta['PID'].astype(str)
pheno['pid'] = pheno['pid'].astype(str)

# Check group and intervention in PHENO
print("\nPHENO 'group' distribution:")
print(pheno.drop_duplicates('pid')['group'].value_counts(dropna=False))

print("\nPHENO 'intervention' distribution:")
print(pheno.drop_duplicates('pid')['intervention'].value_counts(dropna=False))

print("\nPHENO 'sacrificetime' distribution:")
print(pheno.drop_duplicates('pid')['sacrificetime'].value_counts(dropna=False))

# Check time of sample collection / sacrifice
print("\nIs any tissue collected BEFORE sacrifice?")
# Check column names with 'collection' or 'timepoint'
time_cols = [c for c in pheno.columns if any(k in c.lower() for k in ['time', 'sacrifice', 'death', 'visit'])]
print(f"Time-related columns in PHENO: {len(time_cols)}")

# Let's inspect unique animals per tissue in TRNSCRPT_META
tissues_of_interest = ['SKMGN', 'SKMVL', 'WATSC', 'BAT', 'HEART', 'LIVER']
tissue_pids = {}
for t in tmeta['Tissue'].unique():
    pids = set(tmeta[tmeta['Tissue'] == t]['pid'])
    tissue_pids[t] = pids
    print(f"Tissue {t:10}: {len(pids)} unique animals")

# Check overlap between muscle and adipose
skmgn_pids = tissue_pids.get('SKMGN', set())
skmvl_pids = tissue_pids.get('SKMVL', set())
muscle_pids = skmgn_pids.union(skmvl_pids)
watsc_pids = tissue_pids.get('WATSC', set())
bat_pids = tissue_pids.get('BAT', set())
adipose_pids = watsc_pids.union(bat_pids)

print("\n" + "=" * 80)
print("CROSS-TISSUE ANIMAL OVERLAP:")
print(f"Animals with SKMGN: {len(skmgn_pids)}")
print(f"Animals with SKMVL: {len(skmvl_pids)}")
print(f"Animals with ANY Muscle (SKMGN or SKMVL): {len(muscle_pids)}")
print(f"Animals with WATSC (subcutaneous fat): {len(watsc_pids)}")
print(f"Animals with BAT (brown fat): {len(bat_pids)}")
print(f"Animals with BOTH SKMGN and WATSC: {len(skmgn_pids.intersection(watsc_pids))}")
print(f"Animals with BOTH SKMVL and WATSC: {len(skmvl_pids.intersection(watsc_pids))}")
print(f"Animals with ANY Muscle and WATSC: {len(muscle_pids.intersection(watsc_pids))}")
print(f"Animals with ANY Muscle and ANY Adipose: {len(muscle_pids.intersection(adipose_pids))}")

# Group breakdown of animals with both SKMGN and WATSC
paired_pids = skmgn_pids.intersection(watsc_pids)
pheno_unique = pheno.drop_duplicates('pid').set_index('pid')
paired_pheno = pheno_unique.loc[list(paired_pids)]
print("\nPaired Animals (SKMGN + WATSC) by group:")
print(paired_pheno['group'].value_counts(dropna=False))
print("Paired Animals by sex:")
print(paired_pheno['sex'].value_counts(dropna=False))
