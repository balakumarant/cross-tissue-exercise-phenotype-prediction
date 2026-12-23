import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

tmeta['pid'] = tmeta['PID'].astype(str)
pheno['pid'] = pheno['pid'].astype(str)

unique_tmeta_pids = set(tmeta['pid'])
print(f"Total unique animals in TRNSCRPT_META: {len(unique_tmeta_pids)}")

# Check per-tissue PID sets
gastroc_pids = set(tmeta[tmeta['Tissue'] == 'Gastrocnemius Powder']['pid'])
vastus_pids = set(tmeta[tmeta['Tissue'] == 'Vastus Lateralis Powder']['pid'])
wat_pids = set(tmeta[tmeta['Tissue'] == 'White Adipose Powder']['pid'])
bat_pids = set(tmeta[tmeta['Tissue'] == 'Brown Adipose Powder']['pid'])

print(f"Animals with Gastrocnemius: {len(gastroc_pids)}")
print(f"Animals with Vastus Lateralis: {len(vastus_pids)}")
print(f"Animals with White Adipose (WATSC): {len(wat_pids)}")
print(f"Animals with Brown Adipose (BAT): {len(bat_pids)}")

paired_gastroc_wat = gastroc_pids.intersection(wat_pids)
paired_vastus_wat = vastus_pids.intersection(wat_pids)
print(f"Animals with BOTH Gastrocnemius AND White Adipose: {len(paired_gastroc_wat)}")
print(f"Animals with BOTH Vastus Lateralis AND White Adipose: {len(paired_vastus_wat)}")

# Check group, sex, and timepoint for these 50 animals in PHENO
pheno_unique = pheno.drop_duplicates('pid').set_index('pid')
tmeta_animals = pheno_unique.reindex(list(unique_tmeta_pids))

print("\n50 Sequenced Animals breakdown by 'group':")
print(tmeta_animals['group'].value_counts(dropna=False))

print("\n50 Sequenced Animals breakdown by 'intervention':")
print(tmeta_animals['intervention'].value_counts(dropna=False))

print("\n50 Sequenced Animals breakdown by 'sacrificetime':")
print(tmeta_animals['sacrificetime'].value_counts(dropna=False))

print("\n50 Sequenced Animals breakdown by 'sex':")
print(tmeta_animals['sex'].value_counts(dropna=False))

print("\nCrosstab Group x Sex for the 50 sequenced animals:")
print(pd.crosstab(tmeta_animals['group'], tmeta_animals['sex'], margins=True))
