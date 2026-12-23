import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

tmeta['bid'] = tmeta['BID'].astype(int)
pheno['bid'] = pheno['bid'].astype(int)
animal_pheno = pheno.drop_duplicates('bid').set_index('bid')
seq_animals = animal_pheno.reindex(tmeta['bid'].unique())

print("Availability of 'vo2_max_change' by group:")
print(pd.crosstab(seq_animals['group'], seq_animals['calculated.variables.vo2_max_change'].notna()))

print("\nAvailability of 'pct_body_fat_change' by group:")
print(pd.crosstab(seq_animals['group'], seq_animals['calculated.variables.pct_body_fat_change'].notna()))

print("\nAvailability of 'vo2_max_1' (baseline) by group:")
print(pd.crosstab(seq_animals['group'], seq_animals['vo2.max.test.vo2_max_1'].notna()))

print("\nAvailability of 'vo2_max_2' (post) by group:")
print(pd.crosstab(seq_animals['group'], seq_animals['vo2.max.test.vo2_max_2'].notna()))
