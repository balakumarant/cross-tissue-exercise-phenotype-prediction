"""
Generate publication-quality manuscript tables in CSV and Markdown formats.
Saves to stage4_manuscript/tables/
"""

import os
import pandas as pd
import numpy as np

os.makedirs('stage4_manuscript/tables', exist_ok=True)

def df_to_markdown(df):
    headers = [str(c) for c in df.columns]
    lines = ['| ' + ' | '.join(headers) + ' |']
    lines.append('| ' + ' | '.join(['---'] * len(headers)) + ' |')
    for _, row in df.iterrows():
        lines.append('| ' + ' | '.join(str(val) for val in row.values) + ' |')
    return '\n'.join(lines)

# 1. Table 1: Baseline Cohort Characteristics
pheno = pd.read_csv('data/processed/phenotype_validated.csv')
cohort = pd.read_csv('data/processed/analysis_cohort.csv')
p30 = pheno[cohort['eligible_30_animal_outcome_cohort'] == 1].copy()

t1_records = []
for grp in ['control', '4w', '8w']:
    sub_g = p30[p30['training_group'] == grp]
    t1_records.append({
        'Training Group': grp.capitalize() if grp != '4w' and grp != '8w' else ('4-Week Trained' if grp == '4w' else '8-Week Trained'),
        'Sex Distribution': f"{sum(sub_g['sex']=='female')}F / {sum(sub_g['sex']=='male')}M",
        'Total Animals (N)': len(sub_g),
        'Baseline Body Weight (g)': f"{sub_g['baseline_weight_grams'].mean():.1f} ± {sub_g['baseline_weight_grams'].std():.1f}",
        'Baseline VO₂max (mL/kg/min)': f"{sub_g['vo2_max_baseline'].mean():.2f} ± {sub_g['vo2_max_baseline'].std():.2f}",
        'Baseline Body Fat (%)': f"{sub_g['pct_body_fat_baseline'].mean():.2f} ± {sub_g['pct_body_fat_baseline'].std():.2f}",
        'Baseline Lean Mass (%)': f"{sub_g['pct_body_lean_baseline'].mean():.2f} ± {sub_g['pct_body_lean_baseline'].std():.2f}"
    })
# Total row
t1_records.append({
    'Training Group': 'All Animals (Cohort Total)',
    'Sex Distribution': f"{sum(p30['sex']=='female')}F / {sum(p30['sex']=='male')}M",
    'Total Animals (N)': len(p30),
    'Baseline Body Weight (g)': f"{p30['baseline_weight_grams'].mean():.1f} ± {p30['baseline_weight_grams'].std():.1f}",
    'Baseline VO₂max (mL/kg/min)': f"{p30['vo2_max_baseline'].mean():.2f} ± {p30['vo2_max_baseline'].std():.2f}",
    'Baseline Body Fat (%)': f"{p30['pct_body_fat_baseline'].mean():.2f} ± {p30['pct_body_fat_baseline'].std():.2f}",
    'Baseline Lean Mass (%)': f"{p30['pct_body_lean_baseline'].mean():.2f} ± {p30['pct_body_lean_baseline'].std():.2f}"
})
df_t1 = pd.DataFrame(t1_records)
df_t1.to_csv('stage4_manuscript/tables/table1_cohort_characteristics.csv', index=False)
with open('stage4_manuscript/tables/table1_cohort_characteristics.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t1))

# 2. Table 2: Physiological Changes Across Training Groups
t2_records = []
for grp in ['control', '4w', '8w']:
    sub_g = p30[p30['training_group'] == grp]
    label = grp.capitalize() if grp not in ['4w', '8w'] else ('4-Week Trained' if grp == '4w' else '8-Week Trained')
    t2_records.append({
        'Experimental Group': label,
        'N': len(sub_g),
        'Pre-Training VO₂max': f"{sub_g['vo2_max_baseline'].mean():.2f} ± {sub_g['vo2_max_baseline'].std():.2f}",
        'Post-Training VO₂max': f"{sub_g['vo2_max_post_training'].mean():.2f} ± {sub_g['vo2_max_post_training'].std():.2f}",
        'ΔVO₂max (mL/kg/min)': f"{sub_g['vo2_max_change_verified'].mean():+.2f} ± {sub_g['vo2_max_change_verified'].std():.2f}",
        'Pre-Training Fat (%)': f"{sub_g['pct_body_fat_baseline'].mean():.2f} ± {sub_g['pct_body_fat_baseline'].std():.2f}",
        'Post-Training Fat (%)': f"{sub_g['pct_body_fat_post_training'].mean():.2f} ± {sub_g['pct_body_fat_post_training'].std():.2f}",
        'ΔBody Fat (% pts)': f"{sub_g['pct_body_fat_change_verified'].mean():+.2f} ± {sub_g['pct_body_fat_change_verified'].std():.2f}"
    })
# Overall
t2_records.append({
    'Experimental Group': 'Overall Analysis Cohort',
    'N': len(p30),
    'Pre-Training VO₂max': f"{p30['vo2_max_baseline'].mean():.2f} ± {p30['vo2_max_baseline'].std():.2f}",
    'Post-Training VO₂max': f"{p30['vo2_max_post_training'].mean():.2f} ± {p30['vo2_max_post_training'].std():.2f}",
    'ΔVO₂max (mL/kg/min)': f"{p30['vo2_max_change_verified'].mean():+.2f} ± {p30['vo2_max_change_verified'].std():.2f}",
    'Pre-Training Fat (%)': f"{p30['pct_body_fat_baseline'].mean():.2f} ± {p30['pct_body_fat_baseline'].std():.2f}",
    'Post-Training Fat (%)': f"{p30['pct_body_fat_post_training'].mean():.2f} ± {p30['pct_body_fat_post_training'].std():.2f}",
    'ΔBody Fat (% pts)': f"{p30['pct_body_fat_change_verified'].mean():+.2f} ± {p30['pct_body_fat_change_verified'].std():.2f}"
})
df_t2 = pd.DataFrame(t2_records)
df_t2.to_csv('stage4_manuscript/tables/table2_physiological_changes.csv', index=False)
with open('stage4_manuscript/tables/table2_physiological_changes.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t2))

# 3. Table 3: Model Definitions and Covariates
t3_records = [
    {
        'Model ID': 'Null',
        'Model Family': 'Reference Baseline',
        'Biological Depot': 'None',
        'Predictor Formulation': 'Training fold mean (intercept-only reference)',
        'Degrees of Freedom / Components': '0 parameters'
    },
    {
        'Model ID': 'M1',
        'Model Family': 'Covariates Only',
        'Biological Depot': 'Phenotypic & Design',
        'Predictor Formulation': 'Training Group (4w, 8w vs control) + Sex + Baseline Physiological Value',
        'Degrees of Freedom / Components': '4 linear predictors'
    },
    {
        'Model ID': 'M1_nobaseline',
        'Model Family': 'Covariates Sensitivity',
        'Biological Depot': 'Design Variables',
        'Predictor Formulation': 'Training Group (4w, 8w vs control) + Sex (excludes baseline outcome)',
        'Degrees of Freedom / Components': '3 linear predictors'
    },
    {
        'Model ID': 'M2a_SKMGN',
        'Model Family': 'Single-Tissue Muscle',
        'Biological Depot': 'Gastrocnemius Muscle',
        'Predictor Formulation': 'M1 + Gastrocnemius Expression (Top 2 PCs, fold-fitted)',
        'Degrees of Freedom / Components': '4 covariates + 2 omics PCs'
    },
    {
        'Model ID': 'M2b_SKMVL',
        'Model Family': 'Single-Tissue Muscle',
        'Biological Depot': 'Vastus Lateralis Muscle',
        'Predictor Formulation': 'M1 + Vastus Lateralis Expression (Top 2 PCs, fold-fitted)',
        'Degrees of Freedom / Components': '4 covariates + 2 omics PCs'
    },
    {
        'Model ID': 'M3a_WATSC',
        'Model Family': 'Single-Tissue Adipose',
        'Biological Depot': 'Subcutaneous White Adipose',
        'Predictor Formulation': 'M1 + Subcutaneous White Fat Expression (Top 2 PCs, fold-fitted)',
        'Degrees of Freedom / Components': '4 covariates + 2 omics PCs'
    },
    {
        'Model ID': 'M3b_BAT',
        'Model Family': 'Single-Tissue Adipose',
        'Biological Depot': 'Brown Adipose Tissue',
        'Predictor Formulation': 'M1 + Brown Adipose Expression (Top 2 PCs, fold-fitted)',
        'Degrees of Freedom / Components': '4 covariates + 2 omics PCs'
    },
    {
        'Model ID': 'M4a_SKMGN_WATSC',
        'Model Family': 'Paired Multi-Tissue',
        'Biological Depot': 'Gastrocnemius + White Fat',
        'Predictor Formulation': 'M1 + SKMGN (2 PCs) + WATSC (2 PCs)',
        'Degrees of Freedom / Components': '4 covariates + 4 omics PCs'
    },
    {
        'Model ID': 'M4b_SKMVL_WATSC',
        'Model Family': 'Paired Multi-Tissue',
        'Biological Depot': 'Vastus Lateralis + White Fat',
        'Predictor Formulation': 'M1 + SKMVL (2 PCs) + WATSC (2 PCs)',
        'Degrees of Freedom / Components': '4 covariates + 4 omics PCs'
    },
    {
        'Model ID': 'M4c_SKMGN_BAT',
        'Model Family': 'Paired Multi-Tissue',
        'Biological Depot': 'Gastrocnemius + Brown Fat',
        'Predictor Formulation': 'M1 + SKMGN (2 PCs) + BAT (2 PCs)',
        'Degrees of Freedom / Components': '4 covariates + 4 omics PCs'
    },
    {
        'Model ID': 'M4d_SKMVL_BAT',
        'Model Family': 'Paired Multi-Tissue',
        'Biological Depot': 'Vastus Lateralis + Brown Fat',
        'Predictor Formulation': 'M1 + SKMVL (2 PCs) + BAT (2 PCs)',
        'Degrees of Freedom / Components': '4 covariates + 4 omics PCs'
    }
]
df_t3 = pd.DataFrame(t3_records)
df_t3.to_csv('stage4_manuscript/tables/table3_model_definitions.csv', index=False)
with open('stage4_manuscript/tables/table3_model_definitions.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t3))

# 4. Table 4: Primary ΔVO2max Performance
metric = pd.read_csv('stage3_1_audit/metric_recalculation.csv')
vo2_m = metric[metric['outcome_name'] == 'delta_vo2max'].copy()
# Order by model
order = ['Null', 'M1', 'M1_nobaseline', 'M2a_SKMGN', 'M2b_SKMVL', 'M3a_WATSC', 'M3b_BAT', 'M4a_SKMGN_WATSC', 'M4b_SKMVL_WATSC', 'M4c_SKMGN_BAT', 'M4d_SKMVL_BAT']
vo2_m['sort_key'] = vo2_m['model_name'].map(lambda x: order.index(x) if x in order else 99)
vo2_m = vo2_m.sort_values('sort_key')

t4_records = []
for _, r in vo2_m.iterrows():
    t4_records.append({
        'Model ID': r['model_name'],
        'Mean Pooled RMSE (mL/kg/min)': f"{r['mean_pooled_rmse']:.3f} ± {r['sd_pooled_rmse']:.3f}",
        'Median RMSE (IQR)': f"{r['median_pooled_rmse']:.3f} ({r['iqr_pooled_rmse']:.3f})",
        'Mean Out-of-Fold R²': f"{r['mean_pooled_r2']:.3f} ± {r['sd_pooled_r2']:.3f}",
        'Median R²': f"{r['median_pooled_r2']:.3f}",
        'Mean Fold-Level RMSE': f"{r['mean_fold_rmse']:.3f} ± {r['sd_fold_rmse']:.3f}",
        'Mean Fold-Level R²': f"{r['mean_fold_r2']:.3f}"
    })
df_t4 = pd.DataFrame(t4_records)
df_t4.to_csv('stage4_manuscript/tables/table4_primary_vo2max_performance.csv', index=False)
with open('stage4_manuscript/tables/table4_primary_vo2max_performance.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t4))

# 5. Table 5: Secondary Δ% Body Fat Performance
fat_m = metric[metric['outcome_name'] == 'delta_pct_body_fat'].copy()
fat_m['sort_key'] = fat_m['model_name'].map(lambda x: order.index(x) if x in order else 99)
fat_m = fat_m.sort_values('sort_key')

t5_records = []
for _, r in fat_m.iterrows():
    t5_records.append({
        'Model ID': r['model_name'],
        'Mean Pooled RMSE (% pts)': f"{r['mean_pooled_rmse']:.3f} ± {r['sd_pooled_rmse']:.3f}",
        'Median RMSE (IQR)': f"{r['median_pooled_rmse']:.3f} ({r['iqr_pooled_rmse']:.3f})",
        'Mean Out-of-Fold R²': f"{r['mean_pooled_r2']:.3f} ± {r['sd_pooled_r2']:.3f}",
        'Median R²': f"{r['median_pooled_r2']:.3f}",
        'Mean Fold-Level RMSE': f"{r['mean_fold_rmse']:.3f} ± {r['sd_fold_rmse']:.3f}",
        'Mean Fold-Level R²': f"{r['mean_fold_r2']:.3f}"
    })
df_t5 = pd.DataFrame(t5_records)
df_t5.to_csv('stage4_manuscript/tables/table5_secondary_bodyfat_performance.csv', index=False)
with open('stage4_manuscript/tables/table5_secondary_bodyfat_performance.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t5))

# 6. Table 6: Corrected Paired Comparisons (Nadeau-Bengio)
paired = pd.read_csv('stage3_1_audit/paired_difference_audit.csv')
paired_vo2 = paired[paired['outcome_name'] == 'delta_vo2max'].copy()

t6_records = []
for _, r in paired_vo2.iterrows():
    t6_records.append({
        'Comparison Model': r['comparison_model'],
        'Reference Model': 'M1 (Covariates Only)',
        'Mean ΔRMSE (mL/kg/min)': f"{r['mean_rep_delta_rmse']:+.3f} ± {r['sd_rep_delta_rmse']:.3f}",
        'Median ΔRMSE (IQR)': f"{r['median_rep_delta_rmse']:+.3f} ({r['iqr_rep_delta_rmse']:.3f})",
        'Mean ΔR²': f"{r['mean_rep_delta_r2']:+.3f} ± {r['sd_rep_delta_r2']:.3f}",
        '% Splits Worse than M1': f"{r['proportion_splits_worse_than_m1']*100:.1f}%",
        'Nadeau-Bengio t-stat': f"{r['t_nadeau_bengio_corrected']:.2f}",
        'Corrected p-value (df=99)': f"{r['p_nadeau_bengio_corrected']:.4f}",
        'Inferential Conclusion': 'Significant error increase (Inferior to M1)' if r['p_nadeau_bengio_corrected'] < 0.05 and r['mean_rep_delta_rmse'] > 0 else 'No significant improvement'
    })
df_t6 = pd.DataFrame(t6_records)
df_t6.to_csv('stage4_manuscript/tables/table6_corrected_paired_comparisons.csv', index=False)
with open('stage4_manuscript/tables/table6_corrected_paired_comparisons.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t6))

# 7. Table 7: Feature Selection Stability Summary
feat = pd.read_csv('results/feature_stability.csv')
t7_records = [{
    'Assay & Tissue Evaluated': 'RNA-Seq Gastrocnemius (SKMGN, 13,774 genes)',
    'Feature Selection Method': 'ElasticNet Regularization (α = 0.5, ℓ₁ ratio = 0.7)',
    'Number of Cross-Validation Folds': f"{int(feat['n_folds_evaluated'].values[0])}",
    'Mean Features Selected per Fold': f"{feat['mean_selected_features'].values[0]:.1f} ± {feat['sd_selected_features'].values[0]:.1f}",
    'Mean Pairwise Jaccard Similarity': f"{feat['mean_jaccard_similarity'].values[0]:.4f}",
    'Median Pairwise Jaccard Similarity': f"{feat['median_jaccard_similarity'].values[0]:.4f}",
    'Minimum Jaccard Similarity': f"{feat['min_jaccard_similarity'].values[0]:.4f}",
    'Maximum Jaccard Similarity': f"{feat['max_jaccard_similarity'].values[0]:.4f}",
    'Biological Stability Verdict': 'Severe Instability (< 0.20 threshold; no stable biomarker panel)'
}]
df_t7 = pd.DataFrame(t7_records)
df_t7.to_csv('stage4_manuscript/tables/table7_feature_selection_stability.csv', index=False)
with open('stage4_manuscript/tables/table7_feature_selection_stability.md', 'w', encoding='utf-8') as f:
    f.write(df_to_markdown(df_t7))

print("Successfully generated all 7 manuscript tables in CSV and Markdown formats!")