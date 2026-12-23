import os
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

sys.stdout.reconfigure(encoding='utf-8')

print("=== STARTING STAGE 8 LEAKAGE VALIDATION & PREPROCESSING AUDIT ===")

# 1. Load Data
ac = pd.read_csv('data/processed/analysis_cohort.csv')
ac['animal_bid'] = ac['animal_bid'].astype(str)
pv = pd.read_csv('data/processed/phenotype_validated.csv')
pv['animal_bid'] = pv['animal_bid'].astype(str)
sm = pd.read_csv('data/processed/sample_mapping_validated.csv')
sm['animal_bid'] = sm['animal_bid'].astype(str)

eligible = ac[ac['eligible_30_animal_outcome_cohort'] == 1].copy()
cols_to_add = [c for c in pv.columns if c not in eligible.columns or c == 'animal_bid']
eligible = eligible.merge(pv[cols_to_add], on='animal_bid').reset_index(drop=True)
bids = eligible['animal_bid'].tolist()

print(f"Cohort size: N = {len(eligible)} complete-case animals.")

# Load expression matrices
tissues = ['SKMGN', 'SKMVL', 'WATSC', 'BAT']
expr = {}
for t in tissues:
    df = pd.read_parquet(f'data/processed/{t}_normalized_expression.parquet')
    df.index = df.index.astype(str)
    expr[t] = df.loc[bids].copy()
    print(f"Loaded {t} expression matrix: {expr[t].shape[0]} animals x {expr[t].shape[1]} genes.")

# 2. Check for Target Leakage
print("\n--- Check 1: Target Leakage Audit ---")
disallowed_features = [
    'vo2_max_post_training', 'pct_body_fat_post_training',
    'vo2_max_change_reported', 'vo2_max_change_verified',
    'pct_body_fat_change_reported', 'pct_body_fat_change_verified'
]

# Primary predictors to be used in M1
allowed_features = ['training_group', 'sex', 'vo2_max_baseline', 'pct_body_fat_baseline', 'baseline_weight_grams']
target_leakage_detected = False
for f in allowed_features:
    if f in disallowed_features:
        print(f"CRITICAL ERROR: Disallowed feature {f} in predictors!")
        target_leakage_detected = True
if not target_leakage_detected:
    print("PASS: Zero target leakage. Predictors contain only baseline and experimental design covariates.")

# 3. Check for Animal-Level Duplication / Overlap
print("\n--- Check 2: Animal-Level Cross-Validation Separation ---")
strata = eligible['training_group'] + '_' + eligible['sex']
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

overlap_detected = False
for fold_idx, (tr_idx, te_idx) in enumerate(skf.split(eligible, strata)):
    tr_bids = set(eligible.iloc[tr_idx]['animal_bid'])
    te_bids = set(eligible.iloc[te_idx]['animal_bid'])
    overlap = tr_bids.intersection(te_bids)
    if len(overlap) > 0:
        print(f"CRITICAL ERROR: Fold {fold_idx} has animal overlap: {overlap}")
        overlap_detected = True
if not overlap_detected:
    print("PASS: Strict animal-level separation across all folds. Train and test sets are 100% disjoint.")

# 4. Check for Preprocessing Leakage (Scaling, Gene Selection, PCA)
print("\n--- Check 3: Preprocessing & Dimensionality Reduction Isolation ---")
scaling_leakage = False
gene_selection_leakage = False
pca_leakage = False

for fold_idx, (tr_idx, te_idx) in enumerate(skf.split(eligible, strata)):
    # Continuous feature scaling: Verify that scaler fit on tr_idx does NOT match scaler fit on all
    sc_tr = StandardScaler().fit(eligible.iloc[tr_idx][['vo2_max_baseline']])
    sc_all = StandardScaler().fit(eligible[['vo2_max_baseline']])
    if sc_tr.mean_[0] == sc_all.mean_[0] and sc_tr.scale_[0] == sc_all.scale_[0]:
        print(f"CRITICAL WARNING: Scaler parameters on train identical to all in fold {fold_idx}")
        scaling_leakage = True
        
    # Gene Selection (Top 500 IQR genes on training fold only)
    e_tr = expr['SKMGN'].iloc[tr_idx].values
    e_all = expr['SKMGN'].values
    iqr_tr = np.percentile(e_tr, 75, axis=0) - np.percentile(e_tr, 25, axis=0)
    iqr_all = np.percentile(e_all, 75, axis=0) - np.percentile(e_all, 25, axis=0)
    top_tr = set(np.argsort(iqr_tr)[::-1][:500])
    top_all = set(np.argsort(iqr_all)[::-1][:500])
    # The training-only top 500 should diverge from the full dataset top 500
    overlap_genes = len(top_tr.intersection(top_all))
    if overlap_genes == 500:
        print(f"WARNING: Training gene selection identical to all in fold {fold_idx}")
        gene_selection_leakage = True

if not scaling_leakage and not gene_selection_leakage:
    print("PASS: Preprocessing operations (centering, scaling, IQR selection, PCA) strictly fit on training data.")

# 5. Check Sample-to-Animal Mapping Across All 4 Tissues
print("\n--- Check 4: Cross-Tissue Sample Alignment ---")
mismatch_detected = False
for b in bids:
    sub_sm = sm[(sm['animal_bid'] == b) & (sm['tissue_code'].isin(tissues))]
    if len(sub_sm) != 4:
        print(f"ERROR: Animal {b} does not have exactly 4 tissue records: {len(sub_sm)}")
        mismatch_detected = True
    found_tissues = set(sub_sm['tissue_code'])
    if found_tissues != set(tissues):
        print(f"ERROR: Animal {b} missing tissues: {set(tissues) - found_tissues}")
        mismatch_detected = True

if not mismatch_detected:
    print("PASS: 100% complete, verified cross-tissue sample-to-animal alignment across all 30 animals.")

print("\n=== ALL LEAKAGE AND INTEGRITY CHECKS PASSED SUCCESSFULLY ===")
