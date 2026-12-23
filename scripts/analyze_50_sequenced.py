import pandas as pd
import sys

sys.stdout.reconfigure(encoding='utf-8')

pheno = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

# Standardize BID
tmeta['bid'] = tmeta['BID'].astype(int)
pheno['bid'] = pheno['bid'].astype(int)

# In PHENO, each animal (bid) has multiple rows (one per sample/viallabel).
# Let's get animal-level unique metadata
animal_pheno = pheno.drop_duplicates('bid').set_index('bid')

# Get the 50 sequenced animals
seq_animals = animal_pheno.reindex(tmeta['bid'].unique())

print("=" * 80)
print(f"50 Sequenced Animals in TRNSCRPT_META:")
print("\nGroup breakdown:")
print(seq_animals['group'].value_counts(dropna=False))

print("\nIntervention breakdown:")
print(seq_animals['intervention'].value_counts(dropna=False))

print("\nSacrificetime breakdown:")
print(seq_animals['sacrificetime'].value_counts(dropna=False))

print("\nSex breakdown:")
print(seq_animals['sex'].value_counts(dropna=False))

print("\nCrosstab Group x Sex:")
print(pd.crosstab(seq_animals['group'], seq_animals['sex'], margins=True))

# Check Candidate Outcomes for these 50 animals
outcomes = [
    'calculated.variables.pct_body_fat_change',
    'calculated.variables.pct_body_lean_change',
    'calculated.variables.pct_body_fluid_change',
    'calculated.variables.vo2_max_change',
    'calculated.variables.lactate_change_dueto_train',
    'vo2.max.test.vo2_max_1',
    'vo2.max.test.vo2_max_2',
    'nmr.testing.nmr_fat_1',
    'nmr.testing.nmr_fat_2',
    'nmr.testing.nmr_lean_1',
    'nmr.testing.nmr_lean_2',
    'registration.weight'
]

print("\n" + "=" * 80)
print("Candidate Outcomes Availability across 50 Sequenced Animals:")
for oc in outcomes:
    if oc in seq_animals.columns:
        valid_cnt = seq_animals[oc].notna().sum()
        mean_val = seq_animals[oc].mean() if valid_cnt > 0 else np.nan
        print(f"  {oc:45}: {valid_cnt:2d} / 50 valid (Mean: {mean_val:.3f})")
    else:
        print(f"  {oc:45}: Column not found in PHENO!")
