import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

tmeta['bid'] = tmeta['BID'].astype(int)
pheno['bid'] = pheno['bid'].astype(int)
animal_pheno = pheno.drop_duplicates('bid').set_index('bid')
seq_animals = animal_pheno.reindex(tmeta['bid'].unique())

timing_cols = [
    'key.d_arrive',
    'familiarization.d_treadmillbegin',
    'familiarization.d_treadmillcomplete',
    'vo2.max.test.d_visit_1',
    'nmr.testing.d_visit_1',
    'vo2.max.test.d_visit_2',
    'nmr.testing.d_visit_2',
    'key.d_sacrifice',
    'calculated.variables.deathtime_after_train'
]

print("Timing preview for 3 animals in 8w group:")
for c in timing_cols:
    if c in seq_animals.columns:
        print(f"  {c:35}: {seq_animals[seq_animals['group']=='8w'][c].iloc[:3].tolist()}")

print("\nTiming preview for 3 animals in 4w group:")
for c in timing_cols:
    if c in seq_animals.columns:
        print(f"  {c:35}: {seq_animals[seq_animals['group']=='4w'][c].iloc[:3].tolist()}")
