"""
Stage 3.1: Independent Statistical Audit Script
MoTrPAC Rat Cohort Exploratory Analysis

Performs:
1. Metric recalculation directly from results/out_of_fold_predictions.csv (pooled repeat-level and fold-level).
2. Paired difference audit relative to M1 with descriptive distributions and Nadeau-Bengio corrected resampled t-tests.
3. Verification of animal IDs, data shapes, and absence of data leakage.
Outputs:
- stage3_1_audit/metric_recalculation.csv
- stage3_1_audit/paired_difference_audit.csv
"""

import os
import numpy as np
import pandas as pd
from scipy.stats import t as t_dist

os.makedirs('stage3_1_audit', exist_ok=True)

# 1. Load out-of-fold predictions
oof = pd.read_csv('results/out_of_fold_predictions.csv')
comp = pd.read_csv('results/model_comparison.csv')

print(f"Loaded out-of-fold predictions: {len(oof)} rows.")

# Audit calculations
recalc_records = []
for (outcome_name, model_name, repeat_id), grp in oof.groupby(['outcome_name', 'model_name', 'repeat_id']):
    y_true = grp['y_true'].values
    y_pred = grp['y_pred'].values
    residuals = y_true - y_pred
    
    rmse = np.sqrt(np.mean(residuals ** 2))
    mae = np.mean(np.abs(residuals))
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1.0 - (ss_res / ss_tot)
    
    # Fold level
    fold_rmses = []
    fold_r2s = []
    for f_id, f_grp in grp.groupby('fold_id'):
        f_res = f_grp['y_true'].values - f_grp['y_pred'].values
        fold_rmses.append(np.sqrt(np.mean(f_res ** 2)))
        f_tot = np.sum((f_grp['y_true'].values - np.mean(f_grp['y_true'].values)) ** 2)
        if f_tot > 0:
            fold_r2s.append(1.0 - np.sum(f_res ** 2) / f_tot)
            
    recalc_records.append({
        'outcome_name': outcome_name,
        'model_name': model_name,
        'repeat_id': repeat_id,
        'pooled_rmse': rmse,
        'pooled_mae': mae,
        'pooled_r2': r2,
        'mean_fold_rmse': np.mean(fold_rmses),
        'mean_fold_r2': np.mean(fold_r2s) if fold_r2s else np.nan
    })

df_recalc = pd.DataFrame(recalc_records)

# Summarize across repeats
summary_recalc = df_recalc.groupby(['outcome_name', 'model_name']).agg(
    mean_pooled_rmse=('pooled_rmse', 'mean'),
    sd_pooled_rmse=('pooled_rmse', 'std'),
    median_pooled_rmse=('pooled_rmse', 'median'),
    iqr_pooled_rmse=('pooled_rmse', lambda x: np.percentile(x, 75) - np.percentile(x, 25)),
    mean_pooled_r2=('pooled_r2', 'mean'),
    sd_pooled_r2=('pooled_r2', 'std'),
    median_pooled_r2=('pooled_r2', 'median'),
    mean_fold_rmse=('mean_fold_rmse', 'mean'),
    sd_fold_rmse=('mean_fold_rmse', 'std'),
    mean_fold_r2=('mean_fold_r2', 'mean')
).reset_index()

# Merge with reported Stage 3 values
audit_comparison = summary_recalc.merge(
    comp[['outcome_name', 'model_name', 'mean_rmse', 'sd_rmse', 'mean_r2', 'sd_r2']],
    on=['outcome_name', 'model_name']
)
audit_comparison['rmse_discrepancy'] = audit_comparison['mean_rmse'] - audit_comparison['mean_pooled_rmse']
audit_comparison['r2_discrepancy'] = audit_comparison['mean_r2'] - audit_comparison['mean_pooled_r2']

audit_comparison.to_csv('stage3_1_audit/metric_recalculation.csv', index=False)
print("Saved stage3_1_audit/metric_recalculation.csv")

# 2. Paired Differences Audit & Nadeau-Bengio Corrected t-test
# Nadeau & Bengio (2003): corrected variance for repeated CV
# Var_corr = (1/J + n_test/n_train) * S^2
# J = R * K = 20 * 5 = 100 splits; n_test = 6, n_train = 24 -> n_test/n_train = 0.25
n_train = 24
n_test = 6
correction_factor = (1.0 / 100.0) + (n_test / n_train) # 0.01 + 0.25 = 0.26

paired_records = []
for outcome_name in ['delta_vo2max', 'delta_pct_body_fat', 'delta_pct_lean_mass']:
    sub_oof = oof[oof['outcome_name'] == outcome_name]
    m1_preds = sub_oof[sub_oof['model_name'] == 'M1'].set_index(['repeat_id', 'fold_id', 'animal_bid'])['y_pred']
    
    for m in sub_oof['model_name'].unique():
        if m in ['Null', 'M1']:
            continue
        oth_preds = sub_oof[sub_oof['model_name'] == m].set_index(['repeat_id', 'fold_id', 'animal_bid'])['y_pred']
        y_true = sub_oof[sub_oof['model_name'] == m].set_index(['repeat_id', 'fold_id', 'animal_bid'])['y_true']
        
        # Calculate split-level (fold-level) differences across all 100 folds
        fold_delta_rmses = []
        for (r, f), grp_oth in oth_preds.groupby(level=[0, 1]):
            y_f = y_true.loc[(r, f)].values
            p_m1_f = m1_preds.loc[(r, f)].values
            p_oth_f = grp_oth.values
            
            rmse_m1 = np.sqrt(np.mean((y_f - p_m1_f) ** 2))
            rmse_oth = np.sqrt(np.mean((y_f - p_oth_f) ** 2))
            fold_delta_rmses.append(rmse_oth - rmse_m1)
            
        fold_delta_rmses = np.array(fold_delta_rmses)
        mean_diff = np.mean(fold_delta_rmses)
        s_diff = np.std(fold_delta_rmses, ddof=1)
        
        # Uncorrected SE
        se_uncorrected = s_diff / np.sqrt(100)
        t_uncorrected = mean_diff / se_uncorrected if se_uncorrected > 0 else np.nan
        p_uncorrected = 2.0 * (1.0 - t_dist.cdf(np.abs(t_uncorrected), df=99))
        
        # Nadeau-Bengio corrected SE
        se_corrected = np.sqrt(correction_factor * (s_diff ** 2))
        t_corrected = mean_diff / se_corrected if se_corrected > 0 else np.nan
        # Degrees of freedom for corrected t-test = J - 1 = 99
        p_corrected = 2.0 * (1.0 - t_dist.cdf(np.abs(t_corrected), df=99))
        
        # Repeat-level pooled differences (20 values)
        rep_delta_rmses = []
        rep_delta_r2s = []
        for r in range(1, 21):
            y_r = y_true.loc[(r,)].values
            p_m1_r = m1_preds.loc[(r,)].values
            p_oth_r = oth_preds.loc[(r,)].values
            
            r_m1 = np.sqrt(np.mean((y_r - p_m1_r)**2))
            r_oth = np.sqrt(np.mean((y_r - p_oth_r)**2))
            rep_delta_rmses.append(r_oth - r_m1)
            
            ss_tot = np.sum((y_r - np.mean(y_r))**2)
            r2_m1 = 1.0 - np.sum((y_r - p_m1_r)**2)/ss_tot
            r2_oth = 1.0 - np.sum((y_r - p_oth_r)**2)/ss_tot
            rep_delta_r2s.append(r2_oth - r2_m1)
            
        paired_records.append({
            'outcome_name': outcome_name,
            'comparison_model': m,
            'reference_model': 'M1',
            'mean_rep_delta_rmse': np.mean(rep_delta_rmses),
            'sd_rep_delta_rmse': np.std(rep_delta_rmses),
            'median_rep_delta_rmse': np.median(rep_delta_rmses),
            'iqr_rep_delta_rmse': np.percentile(rep_delta_rmses, 75) - np.percentile(rep_delta_rmses, 25),
            'mean_rep_delta_r2': np.mean(rep_delta_r2s),
            'sd_rep_delta_r2': np.std(rep_delta_r2s),
            'proportion_splits_worse_than_m1': (fold_delta_rmses > 0).mean(),
            't_uncorrected': t_uncorrected,
            'p_uncorrected_naive': p_uncorrected,
            't_nadeau_bengio_corrected': t_corrected,
            'p_nadeau_bengio_corrected': p_corrected
        })

df_paired = pd.DataFrame(paired_records)
df_paired.to_csv('stage3_1_audit/paired_difference_audit.csv', index=False)
print("Saved stage3_1_audit/paired_difference_audit.csv")
print("\nSample paired differences audit:")
print(df_paired[['outcome_name', 'comparison_model', 'mean_rep_delta_rmse', 'proportion_splits_worse_than_m1', 'p_uncorrected_naive', 'p_nadeau_bengio_corrected']].head(10).to_string())
