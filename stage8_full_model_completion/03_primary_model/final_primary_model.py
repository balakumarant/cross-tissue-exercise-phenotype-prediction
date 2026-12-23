import os
import sys
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold

sys.stdout.reconfigure(encoding='utf-8')

print("=== EXECUTING FINAL PRIMARY MODEL (M1 RIDGE ALPHA=1.0) ===")

OUTPUT_DIR = 'stage8_full_model_completion/03_primary_model'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1. Load Data
ac = pd.read_csv('data/processed/analysis_cohort.csv')
ac['animal_bid'] = ac['animal_bid'].astype(str)
pv = pd.read_csv('data/processed/phenotype_validated.csv')
pv['animal_bid'] = pv['animal_bid'].astype(str)

eligible = ac[ac['eligible_30_animal_outcome_cohort'] == 1].copy()
cols_to_add = [c for c in pv.columns if c not in eligible.columns or c == 'animal_bid']
eligible = eligible.merge(pv[cols_to_add], on='animal_bid').reset_index(drop=True)
bids = eligible['animal_bid'].tolist()
n_animals = len(eligible)

strata = eligible['training_group'] + '_' + eligible['sex']

# Canonical 20 random seeds matching Stage 3, Stage 7.1, and Stage 7.2 exactly
RANDOM_SEEDS = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
                111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]

outcomes = {
    'delta_vo2max': {
        'target_col': 'vo2_max_change_verified',
        'baseline_col': 'vo2_max_baseline',
        'unit': 'mL/kg/min'
    },
    'delta_pct_body_fat': {
        'target_col': 'pct_body_fat_change_verified',
        'baseline_col': 'pct_body_fat_baseline',
        'unit': '%'
    }
}

metrics_summary = []
all_pred_records = []

for outcome_key, out_info in outcomes.items():
    print(f"\n--- Evaluating Outcome: {outcome_key.upper()} ({out_info['unit']}) ---")
    y = eligible[out_info['target_col']].values
    base_val = eligible[out_info['baseline_col']].values
    
    g_4w = (eligible['training_group'] == '4w').astype(float).values
    g_8w = (eligible['training_group'] == '8w').astype(float).values
    s_male = (eligible['sex'] == 'male').astype(float).values
    
    repeat_rmses = []
    repeat_maes = []
    repeat_r2s = []
    repeat_pearsons = []
    repeat_spearmans = []
    
    # Store predictions for pooled evaluation: shape (20, 30)
    all_oof_preds = np.zeros((len(RANDOM_SEEDS), n_animals))
    
    for rep_idx, seed in enumerate(RANDOM_SEEDS):
        skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
        oof_pred = np.zeros(n_animals)
        
        for fold_idx, (tr_idx, te_idx) in enumerate(skf.split(eligible, strata)):
            # Scale baseline strictly on training fold
            sc = StandardScaler().fit(base_val[tr_idx].reshape(-1, 1))
            base_tr = sc.transform(base_val[tr_idx].reshape(-1, 1)).flatten()
            base_te = sc.transform(base_val[te_idx].reshape(-1, 1)).flatten()
            
            X_tr = np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr])
            X_te = np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te])
            
            reg = Ridge(alpha=1.0).fit(X_tr, y[tr_idx])
            oof_pred[te_idx] = reg.predict(X_te)
            
            # Record fold level predictions
            for te_i in te_idx:
                all_pred_records.append({
                    'outcome_name': outcome_key,
                    'model_id': 'M1_Baseline',
                    'repeat_id': rep_idx + 1,
                    'fold_id': fold_idx + 1,
                    'seed': seed,
                    'animal_bid': eligible.iloc[te_i]['animal_bid'],
                    'training_group': eligible.iloc[te_i]['training_group'],
                    'sex': eligible.iloc[te_i]['sex'],
                    'y_true': y[te_i],
                    'y_pred': oof_pred[te_i],
                    'residual': y[te_i] - oof_pred[te_i]
                })
            
        all_oof_preds[rep_idx, :] = oof_pred
        
        # Compute repeat metrics
        res = y - oof_pred
        rmse = np.sqrt(np.mean(res**2))
        mae = np.mean(np.abs(res))
        ss_res = np.sum(res**2)
        ss_tot = np.sum((y - np.mean(y))**2)
        r2 = 1.0 - (ss_res / ss_tot)
        r, _ = stats.pearsonr(y, oof_pred)
        rho, _ = stats.spearmanr(y, oof_pred)
        
        repeat_rmses.append(rmse)
        repeat_maes.append(mae)
        repeat_r2s.append(r2)
        repeat_pearsons.append(r)
        repeat_spearmans.append(rho)
        
    # Pooled consensus predictions across 20 repeats
    consensus_pred = np.mean(all_oof_preds, axis=0)
    pooled_res = y - consensus_pred
    pooled_rmse = np.sqrt(np.mean(pooled_res**2))
    pooled_mae = np.mean(np.abs(pooled_res))
    pooled_r2 = 1.0 - (np.sum(pooled_res**2) / np.sum((y - np.mean(y))**2))
    pooled_r, _ = stats.pearsonr(y, consensus_pred)
    calib_slope, calib_intercept, _, _, _ = stats.linregress(consensus_pred, y)
    
    rec = {
        'outcome_name': outcome_key,
        'model_id': 'M1_Baseline',
        'algorithm': 'Ridge (alpha=1.0)',
        'repeat_mean_rmse': np.mean(repeat_rmses),
        'repeat_sd_rmse': np.std(repeat_rmses, ddof=1),
        'repeat_mean_mae': np.mean(repeat_maes),
        'repeat_sd_mae': np.std(repeat_maes, ddof=1),
        'repeat_mean_r2': np.mean(repeat_r2s),
        'repeat_sd_r2': np.std(repeat_r2s, ddof=1),
        'repeat_mean_pearson_r': np.mean(repeat_pearsons),
        'repeat_sd_pearson_r': np.std(repeat_pearsons, ddof=1),
        'pooled_oof_rmse': pooled_rmse,
        'pooled_oof_mae': pooled_mae,
        'pooled_oof_r2': pooled_r2,
        'pooled_oof_pearson_r': pooled_r,
        'calibration_slope': calib_slope,
        'calibration_intercept': calib_intercept
    }
    metrics_summary.append(rec)
    
    print(f"Repeat-Mean RMSE: {rec['repeat_mean_rmse']:.4f} +/- {rec['repeat_sd_rmse']:.4f} {out_info['unit']}")
    print(f"Repeat-Mean R2:   {rec['repeat_mean_r2']:.4f} +/- {rec['repeat_sd_r2']:.4f}")
    print(f"Repeat-Mean r:    {rec['repeat_mean_pearson_r']:.4f} +/- {rec['repeat_sd_pearson_r']:.4f}")
    print(f"Pooled OOF RMSE:  {rec['pooled_oof_rmse']:.4f} {out_info['unit']}")
    print(f"Pooled OOF R2:    {rec['pooled_oof_r2']:.4f}")
    print(f"Calibration:      Slope = {calib_slope:.4f}, Intercept = {calib_intercept:.4f}")

df_metrics = pd.DataFrame(metrics_summary)
df_metrics.to_csv(os.path.join(OUTPUT_DIR, 'primary_model_metrics.csv'), index=False)

df_preds = pd.DataFrame(all_pred_records)
df_preds.to_csv(os.path.join(OUTPUT_DIR, 'primary_model_fold_predictions.csv'), index=False)
print("\nSaved primary_model_metrics.csv and primary_model_fold_predictions.csv successfully.")
