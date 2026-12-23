import sys
sys.path.insert(0, 'lib')
import rdata
import os
import pandas as pd
import numpy as np

sys.stdout.reconfigure(encoding='utf-8')

print("=" * 80)
print("STAGE 2: DATA PREPARATION, VALIDATION AND QUALITY CONTROL")
print("=" * 80)

# 1. Load PHENO and TRNSCRPT_META
pheno_raw = pd.read_parquet("data/motrpac/PHENO.parquet")
tmeta_raw = pd.read_parquet("data/motrpac/TRNSCRPT_META.parquet")

print(f"Loaded PHENO: {pheno_raw.shape}")
print(f"Loaded TRNSCRPT_META: {tmeta_raw.shape}")

# Standardize IDs
pheno_raw['bid'] = pheno_raw['bid'].astype(int)
pheno_raw['pid'] = pheno_raw['pid'].astype(int)
pheno_raw['viallabel'] = pheno_raw['viallabel'].astype(str)

tmeta_raw['bid'] = tmeta_raw['BID'].astype(int)
tmeta_raw['pid'] = tmeta_raw['PID'].astype(int)
tmeta_raw['viallabel'] = tmeta_raw['viallabel'].astype(str)

# -------------------------------------------------------------
# PHASE B: SAMPLE MAPPING VALIDATION
# -------------------------------------------------------------
print("\n--- PHASE B: SAMPLE MAPPING VALIDATION ---")

# Check duplicates in tmeta
dup_vials = tmeta_raw[tmeta_raw.duplicated(subset=['viallabel'], keep=False)]
print(f"Duplicate sample IDs (viallabel) in TRNSCRPT_META: {len(dup_vials)}")

# Map tissue names to standardized codes
tissue_map = {
    'Gastrocnemius Powder': 'SKMGN',
    'Vastus Lateralis Powder': 'SKMVL',
    'White Adipose Powder': 'WATSC',
    'Brown Adipose Powder': 'BAT',
    'Heart Powder': 'HEART',
    'Liver Powder': 'LIVER',
    'Kidney Powder': 'KIDNEY',
    'Lung Powder': 'LUNG',
    'Cortex Powder': 'CORTEX',
    'Hippocampus Powder': 'HIPPOC',
    'Hypothalmus Powder': 'HYPOTH',
    'Colon Powder': 'COLON',
    'Small Intestine Powder': 'SMLINT',
    'Spleen Powder': 'SPLEEN',
    'Adrenal Powder': 'ADRNL',
    'Aorta Powder': 'AORTA',
    'PaxGene RNA': 'BLOOD',
    'Testes Powder': 'TESTES',
    'Ovaries Powder': 'OVARY'
}

tmeta_raw['tissue_code'] = tmeta_raw['Tissue'].map(tissue_map).fillna('OTHER')

# Check duplicate animal / tissue combinations
dup_animal_tissue = tmeta_raw[tmeta_raw.duplicated(subset=['bid', 'tissue_code'], keep=False)]
print(f"Duplicate animal/tissue combinations in TRNSCRPT_META: {len(dup_animal_tissue)}")

# Link each sample to animal-level metadata from PHENO
animal_pheno = pheno_raw.drop_duplicates('bid').set_index('bid')

mapping_records = []
for idx, row in tmeta_raw.iterrows():
    b = row['bid']
    p = row['pid']
    vial = row['viallabel']
    tissue_desc = row['Tissue']
    t_code = row['tissue_code']
    
    # Phenotype match
    if b in animal_pheno.index:
        ap = animal_pheno.loc[b]
        group = ap['group']
        intervention = ap['intervention']
        sex = ap['sex']
        sac_time = ap['sacrificetime']
        sac_date = ap['key.d_sacrifice']
        t_death = ap['specimen.collection.t_death']
        death_after_train = ap['calculated.variables.deathtime_after_train']
        
        vo2_pre = ap['vo2.max.test.vo2_max_1']
        vo2_post = ap['vo2.max.test.vo2_max_2']
        vo2_delta = ap['calculated.variables.vo2_max_change']
        
        fat_pre = ap['nmr.testing.nmr_fat_1']
        fat_post = ap['nmr.testing.nmr_fat_2']
        fat_delta = ap['calculated.variables.pct_body_fat_change']
        
        has_complete_outcomes = pd.notna(vo2_delta) and pd.notna(fat_delta)
        match_status = "VERIFIED_MATCHED_COMPLETE_OUTCOME" if has_complete_outcomes else "VERIFIED_MATCHED_INCOMPLETE_OUTCOME"
    else:
        group = intervention = sex = sac_time = sac_date = t_death = death_after_train = None
        vo2_pre = vo2_post = vo2_delta = fat_pre = fat_post = fat_delta = None
        match_status = "UNMATCHED_NO_PHENO"
        
    mapping_records.append({
        'animal_bid': b,
        'animal_pid': p,
        'viallabel': vial,
        'tissue_description': tissue_desc,
        'tissue_code': t_code,
        'training_group': group,
        'intervention': intervention,
        'sex': sex,
        'sacrifice_timepoint': sac_time,
        'sacrifice_date': sac_date,
        'death_time': t_death,
        'seconds_after_last_training': death_after_train,
        'vo2_max_baseline': vo2_pre,
        'vo2_max_post_training': vo2_post,
        'vo2_max_change_reported': vo2_delta,
        'pct_body_fat_baseline': fat_pre,
        'pct_body_fat_post_training': fat_post,
        'pct_body_fat_change_reported': fat_delta,
        'raw_expression_file': f"TRNSCRPT_{t_code}_RAW_COUNTS.rda" if t_code in ['SKMGN', 'SKMVL', 'WATSC', 'BAT'] else None,
        'norm_expression_file': f"TRNSCRPT_{t_code}_NORM_DATA.rda" if t_code in ['SKMGN', 'SKMVL', 'WATSC', 'BAT'] else None,
        'matching_status': match_status
    })

df_sample_map = pd.DataFrame(mapping_records)
df_sample_map.to_csv("data/processed/sample_mapping_validated.csv", index=False)
print(f"Saved data/processed/sample_mapping_validated.csv ({len(df_sample_map)} rows)")
print("Matching status distribution:")
print(df_sample_map['matching_status'].value_counts())

# -------------------------------------------------------------
# PHASE C: PHENOTYPE & OUTCOME VALIDATION
# -------------------------------------------------------------
print("\n--- PHASE C: PHENOTYPE & OUTCOME VALIDATION ---")

# For the 50 sequenced animals, inspect and calculate outcomes
seq_bids = sorted(tmeta_raw['bid'].unique())
pheno_50 = animal_pheno.loc[seq_bids].copy()

# Calculate independent deltas
pheno_50['vo2_max_change_calculated'] = pheno_50['vo2.max.test.vo2_max_2'] - pheno_50['vo2.max.test.vo2_max_1']
pheno_50['pct_body_fat_change_calculated'] = pheno_50['nmr.testing.nmr_fat_2'] - pheno_50['nmr.testing.nmr_fat_1']
pheno_50['pct_body_lean_change_calculated'] = pheno_50['nmr.testing.nmr_lean_2'] - pheno_50['nmr.testing.nmr_lean_1']
pheno_50['lactate_change_calculated'] = pheno_50['vo2.max.test.blactate_end_2'] - pheno_50['vo2.max.test.blactate_begin_1']

# Compare calculated vs reported
vo2_diff = (pheno_50['vo2_max_change_calculated'] - pheno_50['calculated.variables.vo2_max_change']).dropna()
fat_diff = (pheno_50['pct_body_fat_change_calculated'] - pheno_50['calculated.variables.pct_body_fat_change']).dropna()
lean_diff = (pheno_50['pct_body_lean_change_calculated'] - pheno_50['calculated.variables.pct_body_lean_change']).dropna()
lactate_diff = (pheno_50['lactate_change_calculated'] - pheno_50['calculated.variables.lactate_change_dueto_train']).dropna()

print(f"VO2max discrepancy (calculated - reported): max abs diff = {vo2_diff.abs().max():.6e}")
print(f"Body fat % discrepancy (calculated - reported): max abs diff = {fat_diff.abs().max():.6e}")
print(f"Body lean % discrepancy (calculated - reported): max abs diff = {lean_diff.abs().max():.6e}")
print(f"Lactate discrepancy (calculated - reported): max abs diff = {lactate_diff.abs().max():.6e}")

# Build phenotype_validated.csv
pheno_validated_cols = {
    'bid': 'animal_bid',
    'pid': 'animal_pid',
    'sex': 'sex',
    'group': 'training_group',
    'intervention': 'intervention',
    'sacrificetime': 'sacrifice_timepoint',
    'key.d_sacrifice': 'sacrifice_date',
    'specimen.collection.t_death': 'death_time',
    'calculated.variables.deathtime_after_train': 'seconds_after_last_training',
    'registration.weight': 'baseline_weight_grams',
    'familiarization.weight': 'familiarization_weight_grams',
    'vo2.max.test.vo2_max_1': 'vo2_max_baseline',
    'vo2.max.test.vo2_max_2': 'vo2_max_post_training',
    'calculated.variables.vo2_max_change': 'vo2_max_change_reported',
    'vo2_max_change_calculated': 'vo2_max_change_verified',
    'nmr.testing.nmr_fat_1': 'pct_body_fat_baseline',
    'nmr.testing.nmr_fat_2': 'pct_body_fat_post_training',
    'calculated.variables.pct_body_fat_change': 'pct_body_fat_change_reported',
    'pct_body_fat_change_calculated': 'pct_body_fat_change_verified',
    'nmr.testing.nmr_lean_1': 'pct_body_lean_baseline',
    'nmr.testing.nmr_lean_2': 'pct_body_lean_post_training',
    'calculated.variables.pct_body_lean_change': 'pct_body_lean_change_reported',
    'pct_body_lean_change_calculated': 'pct_body_lean_change_verified',
    'vo2.max.test.blactate_begin_1': 'blood_lactate_baseline_pre',
    'vo2.max.test.blactate_end_1': 'blood_lactate_baseline_post',
    'vo2.max.test.blactate_begin_2': 'blood_lactate_followup_pre',
    'vo2.max.test.blactate_end_2': 'blood_lactate_followup_post',
    'calculated.variables.lactate_change_dueto_train': 'lactate_change_reported',
    'lactate_change_calculated': 'lactate_change_verified'
}

df_pheno_val = pheno_50.reset_index()
df_pheno_val_clean = pd.DataFrame()
for old_c, new_c in pheno_validated_cols.items():
    if old_c in df_pheno_val.columns:
        df_pheno_val_clean[new_c] = df_pheno_val[old_c]
    else:
        print(f"Warning: {old_c} not in pheno_50")

df_pheno_val_clean.to_csv("data/processed/phenotype_validated.csv", index=False)
print(f"Saved data/processed/phenotype_validated.csv ({len(df_pheno_val_clean)} rows)")

# -------------------------------------------------------------
# PHASE D: CONSTRUCT ANALYSIS COHORT
# -------------------------------------------------------------
print("\n--- PHASE D: CONSTRUCT ANALYSIS COHORT ---")

# Tissue availability flags for each animal
tissue_flags = tmeta_raw.pivot_table(index='bid', columns='tissue_code', values='viallabel', aggfunc='count').fillna(0)

cohort_df = df_pheno_val_clean.copy()
for t in ['SKMGN', 'SKMVL', 'WATSC', 'BAT']:
    cohort_df[f'has_tissue_{t}'] = cohort_df['animal_bid'].map(lambda b: int(tissue_flags.loc[b, t] > 0) if b in tissue_flags.index and t in tissue_flags.columns else 0)

cohort_df['has_all_4_primary_tissues'] = (
    (cohort_df['has_tissue_SKMGN'] == 1) &
    (cohort_df['has_tissue_SKMVL'] == 1) &
    (cohort_df['has_tissue_WATSC'] == 1) &
    (cohort_df['has_tissue_BAT'] == 1)
).astype(int)

cohort_df['has_complete_vo2_outcome'] = cohort_df['vo2_max_change_verified'].notna().astype(int)
cohort_df['has_complete_fat_outcome'] = cohort_df['pct_body_fat_change_verified'].notna().astype(int)
cohort_df['has_complete_both_outcomes'] = (
    (cohort_df['has_complete_vo2_outcome'] == 1) &
    (cohort_df['has_complete_fat_outcome'] == 1)
).astype(int)

# Analysis cohort eligibility flag
cohort_df['eligible_30_animal_outcome_cohort'] = (
    (cohort_df['has_all_4_primary_tissues'] == 1) &
    (cohort_df['has_complete_both_outcomes'] == 1)
).astype(int)

cohort_df['exclusion_reason'] = np.where(
    cohort_df['eligible_30_animal_outcome_cohort'] == 1,
    "None_Included",
    "Early_Sacrifice_No_Followup_Physiology_Tests"
)

cohort_df.to_csv("data/processed/analysis_cohort.csv", index=False)
print(f"Saved data/processed/analysis_cohort.csv ({len(cohort_df)} rows)")
print("Analysis cohort eligibility breakdown:")
print(cohort_df['eligible_30_animal_outcome_cohort'].value_counts())
print("By group:")
print(pd.crosstab(cohort_df['training_group'], cohort_df['eligible_30_animal_outcome_cohort'], margins=True))

# -------------------------------------------------------------
# PHASE E & F: RNA-SEQ INPUT VALIDATION & TISSUE MATRICES
# -------------------------------------------------------------
print("\n--- PHASE E & F: RNA-SEQ VALIDATION & MATRIX EXTRACTION ---")

manifest_rows = []

for t_code in ['SKMGN', 'SKMVL', 'WATSC', 'BAT']:
    norm_file = f"TRNSCRPT_{t_code}_NORM_DATA.rda"
    raw_file = f"TRNSCRPT_{t_code}_RAW_COUNTS.rda"
    
    # 1. Parse Normalized Matrix
    p_norm = rdata.parser.parse_file(os.path.join("data/raw", norm_file))
    c_norm = rdata.conversion.convert(p_norm)
    df_norm = c_norm[f"TRNSCRPT_{t_code}_NORM_DATA"]
    
    # 2. Parse Raw Counts Matrix
    p_raw = rdata.parser.parse_file(os.path.join("data/raw", raw_file))
    c_raw = rdata.conversion.convert(p_raw)
    df_raw = c_raw[f"TRNSCRPT_{t_code}_RAW_COUNTS"]
    
    print(f"\nTissue {t_code}:")
    print(f"  Normalized Matrix Shape: {df_norm.shape}")
    print(f"  Raw Counts Matrix Shape: {df_raw.shape}")
    
    # Gene ID verification
    gene_ids_norm = df_norm['feature_ID'].tolist()
    gene_ids_raw = df_raw['feature_ID'].tolist()
    print(f"  Normalized unique genes: {len(set(gene_ids_norm))} / {len(gene_ids_norm)}")
    print(f"  Raw Counts unique genes: {len(set(gene_ids_raw))} / {len(gene_ids_raw)}")
    
    # Sample vials (columns 4 to end)
    vials_norm = df_norm.columns[4:].tolist()
    vials_raw = df_raw.columns[4:].tolist()
    print(f"  Normalized vial count: {len(vials_norm)}, Raw vial count: {len(vials_raw)}")
    
    # Check vial matching against tmeta
    tmeta_tissue = tmeta_raw[tmeta_raw['tissue_code'] == t_code]
    vial_to_bid = dict(zip(tmeta_tissue['viallabel'], tmeta_tissue['bid']))
    
    matched_vials = [v for v in vials_norm if v in vial_to_bid]
    print(f"  Vials matched to animal BIDs: {len(matched_vials)} / {len(vials_norm)}")
    
    # Build animal-indexed normalized matrix
    # Set index to feature_ID
    norm_expr = df_norm.set_index('feature_ID').iloc[:, 3:] # keep only sample vials
    # Rename columns from viallabel to animal_bid
    norm_expr.columns = [vial_to_bid[v] for v in norm_expr.columns]
    # Transpose so rows = animals (BIDs), cols = genes
    norm_expr_t = norm_expr.T
    norm_expr_t.index.name = "animal_bid"
    # Sort index
    norm_expr_t = norm_expr_t.sort_index()
    
    # Save normalized matrix
    norm_expr_t.to_parquet(f"data/processed/{t_code}_normalized_expression.parquet")
    norm_expr_t.to_csv(f"data/processed/{t_code}_normalized_expression.csv.gz", compression="gzip")
    print(f"  Saved data/processed/{t_code}_normalized_expression.parquet ({norm_expr_t.shape})")
    
    # Build animal-indexed raw counts matrix
    raw_expr = df_raw.set_index('feature_ID').iloc[:, 3:]
    raw_expr.columns = [vial_to_bid[v] for v in raw_expr.columns]
    raw_expr_t = raw_expr.T
    raw_expr_t.index.name = "animal_bid"
    raw_expr_t = raw_expr_t.sort_index()
    
    raw_expr_t.to_parquet(f"data/processed/{t_code}_raw_counts.parquet")
    print(f"  Saved data/processed/{t_code}_raw_counts.parquet ({raw_expr_t.shape})")
    
    # Summarize QC metrics
    zero_frac_raw = (raw_expr_t == 0).sum().sum() / (raw_expr_t.shape[0] * raw_expr_t.shape[1])
    min_norm = norm_expr_t.min().min()
    max_norm = norm_expr_t.max().max()
    mean_lib_size = raw_expr_t.sum(axis=1).mean()
    
    manifest_rows.append({
        'tissue_code': t_code,
        'tissue_description': tmeta_tissue['Tissue'].iloc[0],
        'raw_counts_file': raw_file,
        'norm_data_file': norm_file,
        'num_animals': norm_expr_t.shape[0],
        'num_genes_raw': raw_expr_t.shape[1],
        'num_genes_norm_filtered': norm_expr_t.shape[1],
        'raw_zero_fraction': round(zero_frac_raw, 4),
        'norm_min_val': round(float(min_norm), 3),
        'norm_max_val': round(float(max_norm), 3),
        'mean_library_size': round(float(mean_lib_size), 1),
        'processed_norm_parquet': f"data/processed/{t_code}_normalized_expression.parquet",
        'processed_raw_parquet': f"data/processed/{t_code}_raw_counts.parquet"
    })

df_manifest = pd.DataFrame(manifest_rows)
df_manifest.to_csv("data/processed/expression_sample_manifest.csv", index=False)
print("\nSaved data/processed/expression_sample_manifest.csv!")
print(df_manifest.to_string())
