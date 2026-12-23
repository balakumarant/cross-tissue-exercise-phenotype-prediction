import os
import sys
import numpy as np
import pandas as pd
from scipy import stats

sys.stdout.reconfigure(encoding='utf-8')

OUTPUT_DIR = 'stage7_2_independent_validation'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1. Load OOF predictions from Stage 7.1
df_oof = pd.read_csv('stage7_1_model_optimisation/oof_predictions.csv')
df_oof['animal_bid'] = df_oof['animal_bid'].astype(str)

print("=== STARTING STAGE 7.2 INDEPENDENT STATISTICAL VALIDATION PIPELINE ===")
print(f"Loaded {len(df_oof)} OOF prediction records.")

# -------------------------------------------------------------
# TABLE 1: baseline_and_optimised_reproduction.csv
# Models to reproduce and verify:
# - Original VO2max M1 (Ridge alpha=1.0)
# - Optimised VO2max Ridge (alpha=0.1)
# - OLS comparison model (M1_OLS)
# - Best transcriptomic comparison (Tx_M4a_PLS_Tuned and Tx_M2a_SKMGN_PCA1)
# - Original Body Fat M1 (Ridge alpha=1.0)
# - Optimised Body Fat Interaction (FE5_M1_plus_GroupSex_Interact, alpha=0.5)
# -------------------------------------------------------------
models_to_verify = [
    ('delta_vo2max', 'M1_Baseline', 'Original M1 Baseline (Ridge alpha=1.0)'),
    ('delta_vo2max', 'Algo_Ridge_Tuned', 'Optimised VO2max Ridge (alpha=0.1)'),
    ('delta_vo2max', 'M1_OLS', 'Unpenalized OLS Baseline (M1_OLS)'),
    ('delta_vo2max', 'Tx_M4a_PLS_Tuned', 'Multi-Tissue PLS Comparison (Tx_M4a_PLS_Tuned)'),
    ('delta_vo2max', 'Tx_M2a_SKMGN_PCA1', 'Single-Tissue SKMGN PC1 (Tx_M2a_SKMGN_PCA1)'),
    ('delta_pct_body_fat', 'M1_Baseline', 'Original M1 Baseline (Ridge alpha=1.0)'),
    ('delta_pct_body_fat', 'FE5_M1_plus_GroupSex_Interact', 'Optimised Interaction Ridge (alpha=0.5)'),
    ('delta_pct_body_fat', 'M1_OLS', 'Unpenalized OLS Baseline (M1_OLS)'),
    ('delta_pct_body_fat', 'Tx_M4a_PLS_Tuned', 'Multi-Tissue PLS Comparison (Tx_M4a_PLS_Tuned)')
]

reprod_records = []
for out_name, mid, desc in models_to_verify:
    sub = df_oof[(df_oof['outcome_name'] == out_name) & (df_oof['model_id'] == mid)]
    
    # Repeat-level metrics
    rep_metrics = []
    for rep_id, grp in sub.groupby('repeat_id'):
        res = grp['y_true'].values - grp['y_pred'].values
        rmse = np.sqrt(np.mean(res**2))
        mae = np.mean(np.abs(res))
        ss_res = np.sum(res**2)
        ss_tot = np.sum((grp['y_true'].values - np.mean(grp['y_true'].values))**2)
        r2 = 1.0 - (ss_res / ss_tot)
        r, _ = stats.pearsonr(grp['y_true'].values, grp['y_pred'].values)
        rep_metrics.append({'rmse': rmse, 'mae': mae, 'r2': r2, 'pearson_r': r})
    df_rep = pd.DataFrame(rep_metrics)
    
    # Animal-level mean prediction (pooled across 20 repeats)
    an_mean = sub.groupby('animal_bid')[['y_true', 'y_pred']].mean()
    pooled_res = an_mean['y_true'].values - an_mean['y_pred'].values
    pooled_rmse = np.sqrt(np.mean(pooled_res**2))
    pooled_mae = np.mean(np.abs(pooled_res))
    ss_res_pool = np.sum(pooled_res**2)
    ss_tot_pool = np.sum((an_mean['y_true'].values - np.mean(an_mean['y_true'].values))**2)
    pooled_r2 = 1.0 - (ss_res_pool / ss_tot_pool)
    pooled_r, _ = stats.pearsonr(an_mean['y_true'].values, an_mean['y_pred'].values)
    slope, intercept, _, _, _ = stats.linregress(an_mean['y_pred'].values, an_mean['y_true'].values)
    
    reprod_records.append({
        'outcome_name': out_name,
        'model_id': mid,
        'model_description': desc,
        'repeat_mean_rmse': round(df_rep['rmse'].mean(), 4),
        'repeat_sd_rmse': round(df_rep['rmse'].std(), 4),
        'repeat_mean_mae': round(df_rep['mae'].mean(), 4),
        'repeat_sd_mae': round(df_rep['mae'].std(), 4),
        'repeat_mean_r2': round(df_rep['r2'].mean(), 4),
        'repeat_sd_r2': round(df_rep['r2'].std(), 4),
        'repeat_mean_pearson_r': round(df_rep['pearson_r'].mean(), 4),
        'pooled_oof_rmse': round(pooled_rmse, 4),
        'pooled_oof_mae': round(pooled_mae, 4),
        'pooled_oof_r2': round(pooled_r2, 4),
        'pooled_oof_pearson_r': round(pooled_r, 4),
        'calibration_slope': round(slope, 4),
        'calibration_intercept': round(intercept, 4)
    })

df_reprod = pd.DataFrame(reprod_records)
df_reprod.to_csv(os.path.join(OUTPUT_DIR, 'baseline_and_optimised_reproduction.csv'), index=False)
print("Saved baseline_and_optimised_reproduction.csv.")

# -------------------------------------------------------------
# TABLE 2: repeat_level_performance.csv
# Full record across all 20 repeats for the primary comparisons
# -------------------------------------------------------------
repeat_records = []
for rep_id in range(1, 21):
    # VO2max
    v_m1 = df_oof[(df_oof['outcome_name'] == 'delta_vo2max') & (df_oof['model_id'] == 'M1_Baseline') & (df_oof['repeat_id'] == rep_id)]
    v_opt = df_oof[(df_oof['outcome_name'] == 'delta_vo2max') & (df_oof['model_id'] == 'Algo_Ridge_Tuned') & (df_oof['repeat_id'] == rep_id)]
    v_ols = df_oof[(df_oof['outcome_name'] == 'delta_vo2max') & (df_oof['model_id'] == 'M1_OLS') & (df_oof['repeat_id'] == rep_id)]
    
    # Body Fat
    f_m1 = df_oof[(df_oof['outcome_name'] == 'delta_pct_body_fat') & (df_oof['model_id'] == 'M1_Baseline') & (df_oof['repeat_id'] == rep_id)]
    f_opt = df_oof[(df_oof['outcome_name'] == 'delta_pct_body_fat') & (df_oof['model_id'] == 'FE5_M1_plus_GroupSex_Interact') & (df_oof['repeat_id'] == rep_id)]
    
    def calc_metrics(df_sub):
        res = df_sub['y_true'].values - df_sub['y_pred'].values
        rmse = np.sqrt(np.mean(res**2))
        mae = np.mean(np.abs(res))
        ss_res = np.sum(res**2)
        ss_tot = np.sum((df_sub['y_true'].values - np.mean(df_sub['y_true'].values))**2)
        r2 = 1.0 - (ss_res / ss_tot)
        return rmse, mae, r2
        
    v_m1_rmse, v_m1_mae, v_m1_r2 = calc_metrics(v_m1)
    v_opt_rmse, v_opt_mae, v_opt_r2 = calc_metrics(v_opt)
    v_ols_rmse, v_ols_mae, v_ols_r2 = calc_metrics(v_ols)
    
    f_m1_rmse, f_m1_mae, f_m1_r2 = calc_metrics(f_m1)
    f_opt_rmse, f_opt_mae, f_opt_r2 = calc_metrics(f_opt)
    
    repeat_records.append({
        'repeat_id': rep_id,
        'vo2max_m1_rmse': round(v_m1_rmse, 4),
        'vo2max_m1_r2': round(v_m1_r2, 4),
        'vo2max_tuned_rmse': round(v_opt_rmse, 4),
        'vo2max_tuned_r2': round(v_opt_r2, 4),
        'vo2max_ols_rmse': round(v_ols_rmse, 4),
        'vo2max_ols_r2': round(v_ols_r2, 4),
        'vo2max_delta_rmse_tuned_minus_m1': round(v_opt_rmse - v_m1_rmse, 4),
        'vo2max_delta_r2_tuned_minus_m1': round(v_opt_r2 - v_m1_r2, 4),
        'bodyfat_m1_rmse': round(f_m1_rmse, 4),
        'bodyfat_m1_r2': round(f_m1_r2, 4),
        'bodyfat_fe5_rmse': round(f_opt_rmse, 4),
        'bodyfat_fe5_r2': round(f_opt_r2, 4),
        'bodyfat_delta_rmse_fe5_minus_m1': round(f_opt_rmse - f_m1_rmse, 4),
        'bodyfat_delta_r2_fe5_minus_m1': round(f_opt_r2 - f_m1_r2, 4)
    })

df_repeat = pd.DataFrame(repeat_records)
df_repeat.to_csv(os.path.join(OUTPUT_DIR, 'repeat_level_performance.csv'), index=False)
print("Saved repeat_level_performance.csv.")

# -------------------------------------------------------------
# TABLE 3: paired_prediction_error_analysis.csv
# Statistical paired difference testing at animal and repeat levels
# -------------------------------------------------------------
# Animal level for VO2max
vo2_m1_all = df_oof[(df_oof['outcome_name'] == 'delta_vo2max') & (df_oof['model_id'] == 'M1_Baseline')]
vo2_opt_all = df_oof[(df_oof['outcome_name'] == 'delta_vo2max') & (df_oof['model_id'] == 'Algo_Ridge_Tuned')]

vo2_m1_an = vo2_m1_all.groupby('animal_bid').apply(lambda g: pd.Series({
    'mse': np.mean((g['y_true'] - g['y_pred'])**2),
    'mae': np.mean(np.abs(g['y_true'] - g['y_pred']))
}))
vo2_opt_an = vo2_opt_all.groupby('animal_bid').apply(lambda g: pd.Series({
    'mse': np.mean((g['y_true'] - g['y_pred'])**2),
    'mae': np.mean(np.abs(g['y_true'] - g['y_pred']))
}))

# Animal level for Body Fat
fat_m1_all = df_oof[(df_oof['outcome_name'] == 'delta_pct_body_fat') & (df_oof['model_id'] == 'M1_Baseline')]
fat_fe5_all = df_oof[(df_oof['outcome_name'] == 'delta_pct_body_fat') & (df_oof['model_id'] == 'FE5_M1_plus_GroupSex_Interact')]

fat_m1_an = fat_m1_all.groupby('animal_bid').apply(lambda g: pd.Series({
    'mse': np.mean((g['y_true'] - g['y_pred'])**2),
    'mae': np.mean(np.abs(g['y_true'] - g['y_pred']))
}))
fat_fe5_an = fat_fe5_all.groupby('animal_bid').apply(lambda g: pd.Series({
    'mse': np.mean((g['y_true'] - g['y_pred'])**2),
    'mae': np.mean(np.abs(g['y_true'] - g['y_pred']))
}))

paired_analysis_records = []

for out_label, m1_df, test_df, model_comp_name in [
    ('delta_vo2max', vo2_m1_an, vo2_opt_an, 'Tuned Ridge (alpha=0.1) vs M1 (alpha=1.0)'),
    ('delta_pct_body_fat', fat_m1_an, fat_fe5_an, 'FE5 GroupxSex Ridge (alpha=0.5) vs M1 (alpha=1.0)')
]:
    d_mse = m1_df['mse'] - test_df['mse'] # positive = test model has lower error
    d_mae = m1_df['mae'] - test_df['mae']
    
    t_stat_mse, p_val_mse = stats.ttest_1samp(d_mse, 0)
    w_stat_mse, p_w_mse = stats.wilcoxon(d_mse)
    
    t_stat_mae, p_val_mae = stats.ttest_1samp(d_mae, 0)
    w_stat_mae, p_w_mae = stats.wilcoxon(d_mae)
    
    # 95% CI on difference
    ci_mse = stats.t.interval(0.95, df=len(d_mse)-1, loc=d_mse.mean(), scale=stats.sem(d_mse))
    ci_mae = stats.t.interval(0.95, df=len(d_mae)-1, loc=d_mae.mean(), scale=stats.sem(d_mae))
    
    # Nadeau-Bengio corrected repeated CV t-test across 100 folds
    # n_train=24, n_test=6, R=20, K=5 -> n_test/n_train = 0.25, total folds = 100
    # correction factor = (1/100 + 0.25)
    # Get repeat differences
    if out_label == 'delta_vo2max':
        rep_diff_rmse = df_repeat['vo2max_delta_rmse_tuned_minus_m1'].values
    else:
        rep_diff_rmse = df_repeat['bodyfat_delta_rmse_fe5_minus_m1'].values
    nb_variance = (1.0/100.0 + 6.0/24.0) * np.var(rep_diff_rmse, ddof=1)
    nb_se = np.sqrt(nb_variance)
    nb_t = np.mean(rep_diff_rmse) / nb_se if nb_se > 0 else 0.0
    nb_p = 2.0 * (1.0 - stats.t.cdf(np.abs(nb_t), df=19))
    
    paired_analysis_records.append({
        'outcome_name': out_label,
        'comparison': model_comp_name,
        'n_animals': len(d_mse),
        'mean_paired_mse_reduction': round(d_mse.mean(), 4),
        'sem_paired_mse_reduction': round(stats.sem(d_mse), 4),
        'ci95_lower_mse': round(ci_mse[0], 4),
        'ci95_upper_mse': round(ci_mse[1], 4),
        'animal_paired_t_stat_mse': round(t_stat_mse, 4),
        'animal_paired_p_value_mse': round(p_val_mse, 4),
        'wilcoxon_signed_rank_p_mse': round(p_w_mse, 4),
        'mean_paired_mae_reduction': round(d_mae.mean(), 4),
        'sem_paired_mae_reduction': round(stats.sem(d_mae), 4),
        'ci95_lower_mae': round(ci_mae[0], 4),
        'ci95_upper_mae': round(ci_mae[1], 4),
        'animal_paired_t_stat_mae': round(t_stat_mae, 4),
        'animal_paired_p_value_mae': round(p_val_mae, 4),
        'wilcoxon_signed_rank_p_mae': round(p_w_mae, 4),
        'nadeau_bengio_corrected_t': round(nb_t, 4),
        'nadeau_bengio_corrected_p': round(nb_p, 4),
        'statistically_significant_at_alpha_0_05': bool(p_val_mse < 0.05 and nb_p < 0.05)
    })

df_paired = pd.DataFrame(paired_analysis_records)
df_paired.to_csv(os.path.join(OUTPUT_DIR, 'paired_prediction_error_analysis.csv'), index=False)
print("Saved paired_prediction_error_analysis.csv.")
print("=== PIPELINE QUANTITATIVE TABLES COMPLETE ===")
