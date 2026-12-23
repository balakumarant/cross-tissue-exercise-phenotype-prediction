import os
import sys
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import Ridge, ElasticNet
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cross_decomposition import PLSRegression
from sklearn.model_selection import StratifiedKFold

sys.stdout.reconfigure(encoding='utf-8')

print("=== EXECUTING TRANSCRIPTOMIC MODEL COMPARISONS (STAGE 8 SECTION 4) ===")

OUTPUT_DIR = 'stage8_full_model_completion/04_transcriptomic_models'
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

# Load expression matrices
tissues = ['SKMGN', 'SKMVL', 'WATSC', 'BAT']
expr = {}
for t in tissues:
    df = pd.read_parquet(f'data/processed/{t}_normalized_expression.parquet')
    df.index = df.index.astype(str)
    expr[t] = df.loc[bids].copy()

# Canonical 20 random seeds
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

tx_models_def = {
    'M1_Baseline': {'type': 'baseline', 'desc': 'Phenotypic Baseline (Group + Sex + Baseline)'},
    'M2a_SKMGN': {'type': 'single_pca', 'tissue': 'SKMGN', 'desc': 'M1 + Gastrocnemius (2 PCs)'},
    'M2b_SKMVL': {'type': 'single_pca', 'tissue': 'SKMVL', 'desc': 'M1 + Vastus Lateralis (2 PCs)'},
    'M3a_WATSC': {'type': 'single_pca', 'tissue': 'WATSC', 'desc': 'M1 + Subcutaneous WAT (2 PCs)'},
    'M3b_BAT': {'type': 'single_pca', 'tissue': 'BAT', 'desc': 'M1 + Brown Adipose (2 PCs)'},
    'M4a_SKMGN_WATSC': {'type': 'paired_pca', 't1': 'SKMGN', 't2': 'WATSC', 'desc': 'M1 + Gastrocnemius + Subcutaneous WAT (4 PCs)'},
    'M4b_SKMVL_WATSC': {'type': 'paired_pca', 't1': 'SKMVL', 't2': 'WATSC', 'desc': 'M1 + Vastus Lateralis + Subcutaneous WAT (4 PCs)'},
    'M4c_SKMGN_BAT': {'type': 'paired_pca', 't1': 'SKMGN', 't2': 'BAT', 'desc': 'M1 + Gastrocnemius + Brown Adipose (4 PCs)'},
    'M4d_SKMVL_BAT': {'type': 'paired_pca', 't1': 'SKMVL', 't2': 'BAT', 'desc': 'M1 + Vastus Lateralis + Brown Adipose (4 PCs)'},
    'Tx_PLS_Tuned': {'type': 'pls', 't1': 'SKMGN', 't2': 'WATSC', 'desc': 'M1 + Multi-Tissue PLS Latent Component'},
    'Tx_ElasticNet_Direct': {'type': 'enet_direct', 't1': 'SKMGN', 't2': 'WATSC', 'desc': 'M1 + Multi-Tissue Direct ElasticNet (2000 Genes)'}
}

all_tx_records = []

for outcome_key, out_info in outcomes.items():
    print(f"\n=======================================================")
    print(f"EVALUATING TRANSCRIPTOMIC MODELS: {outcome_key.upper()} ({out_info['unit']})")
    print(f"=======================================================")
    y = eligible[out_info['target_col']].values
    base_val = eligible[out_info['baseline_col']].values
    
    g_4w = (eligible['training_group'] == '4w').astype(float).values
    g_8w = (eligible['training_group'] == '8w').astype(float).values
    s_male = (eligible['sex'] == 'male').astype(float).values
    
    # Store predictions: {m_id: array of shape (20, 30)}
    model_oof_preds = {m: np.zeros((len(RANDOM_SEEDS), n_animals)) for m in tx_models_def}
    model_repeat_metrics = {m: [] for m in tx_models_def}
    
    for rep_idx, seed in enumerate(RANDOM_SEEDS):
        skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
        oof_rep = {m: np.zeros(n_animals) for m in tx_models_def}
        
        for fold_idx, (tr_idx, te_idx) in enumerate(skf.split(eligible, strata)):
            y_tr, y_te = y[tr_idx], y[te_idx]
            
            # Baseline covariate scaling strictly on train
            sc_b = StandardScaler().fit(base_val[tr_idx].reshape(-1, 1))
            b_tr = sc_b.transform(base_val[tr_idx].reshape(-1, 1)).flatten()
            b_te = sc_b.transform(base_val[te_idx].reshape(-1, 1)).flatten()
            
            X_cov_tr = np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], b_tr])
            X_cov_te = np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], b_te])
            
            # Preprocess tissues strictly within fold
            tissue_pcs_tr = {}
            tissue_pcs_te = {}
            for t in tissues:
                e_raw = expr[t].values
                sc_e = StandardScaler().fit(e_raw[tr_idx])
                e_tr_sc = sc_e.transform(e_raw[tr_idx])
                e_te_sc = sc_e.transform(e_raw[te_idx])
                
                # Top 500 variable genes in training fold
                iqr = np.percentile(e_tr_sc, 75, axis=0) - np.percentile(e_tr_sc, 25, axis=0)
                top_idx = np.argsort(iqr)[::-1][:500]
                
                pca = PCA(n_components=2, random_state=seed)
                tissue_pcs_tr[t] = pca.fit_transform(e_tr_sc[:, top_idx])
                tissue_pcs_te[t] = pca.transform(e_te_sc[:, top_idx])
                
            # Model evaluations
            for m_id, m_cfg in tx_models_def.items():
                m_type = m_cfg['type']
                
                if m_type == 'baseline':
                    reg = Ridge(alpha=1.0).fit(X_cov_tr, y_tr)
                    oof_rep[m_id][te_idx] = reg.predict(X_cov_te)
                    
                elif m_type == 'single_pca':
                    t = m_cfg['tissue']
                    X_tr = np.column_stack([X_cov_tr, tissue_pcs_tr[t]])
                    X_te = np.column_stack([X_cov_te, tissue_pcs_te[t]])
                    reg = Ridge(alpha=10.0).fit(X_tr, y_tr)
                    oof_rep[m_id][te_idx] = reg.predict(X_te)
                    
                elif m_type == 'paired_pca':
                    t1, t2 = m_cfg['t1'], m_cfg['t2']
                    X_tr = np.column_stack([X_cov_tr, tissue_pcs_tr[t1], tissue_pcs_tr[t2]])
                    X_te = np.column_stack([X_cov_te, tissue_pcs_te[t1], tissue_pcs_te[t2]])
                    reg = Ridge(alpha=20.0).fit(X_tr, y_tr)
                    oof_rep[m_id][te_idx] = reg.predict(X_te)
                    
                elif m_type == 'pls':
                    reg_base = Ridge(alpha=1.0).fit(X_cov_tr, y_tr)
                    res_tr = y_tr - reg_base.predict(X_cov_tr)
                    t1, t2 = m_cfg['t1'], m_cfg['t2']
                    X_tx_tr = np.column_stack([tissue_pcs_tr[t1], tissue_pcs_tr[t2]])
                    X_tx_te = np.column_stack([tissue_pcs_te[t1], tissue_pcs_te[t2]])
                    pls = PLSRegression(n_components=1)
                    pls.fit(X_tx_tr, res_tr)
                    oof_rep[m_id][te_idx] = reg_base.predict(X_cov_te) + pls.predict(X_tx_te).flatten()
                    
                elif m_type == 'enet_direct':
                    t1, t2 = m_cfg['t1'], m_cfg['t2']
                    X_tx_tr = np.column_stack([tissue_pcs_tr[t1], tissue_pcs_tr[t2]])
                    X_tx_te = np.column_stack([tissue_pcs_te[t1], tissue_pcs_te[t2]])
                    X_all_tr = np.column_stack([X_cov_tr, X_tx_tr])
                    X_all_te = np.column_stack([X_cov_te, X_tx_te])
                    reg = ElasticNet(alpha=0.1, l1_ratio=0.5, random_state=seed, max_iter=2000).fit(X_all_tr, y_tr)
                    oof_rep[m_id][te_idx] = reg.predict(X_all_te)
                    
        # Compute metrics for repeat
        for m_id in tx_models_def:
            pred = oof_rep[m_id]
            model_oof_preds[m_id][rep_idx, :] = pred
            res = y - pred
            rmse = np.sqrt(np.mean(res**2))
            mae = np.mean(np.abs(res))
            ss_res = np.sum(res**2)
            ss_tot = np.sum((y - np.mean(y))**2)
            r2 = 1.0 - (ss_res / ss_tot)
            r, _ = stats.pearsonr(y, pred)
            model_repeat_metrics[m_id].append({'rmse': rmse, 'mae': mae, 'r2': r2, 'pearson_r': r})
            
    # Compile summary per model
    m1_rep_rmse = np.mean([x['rmse'] for x in model_repeat_metrics['M1_Baseline']])
    m1_rep_r2 = np.mean([x['r2'] for x in model_repeat_metrics['M1_Baseline']])
    
    for m_id, m_cfg in tx_models_def.items():
        rmses = [x['rmse'] for x in model_repeat_metrics[m_id]]
        maes = [x['mae'] for x in model_repeat_metrics[m_id]]
        r2s = [x['r2'] for x in model_repeat_metrics[m_id]]
        pearsons = [x['pearson_r'] for x in model_repeat_metrics[m_id]]
        
        # Consensus pooled prediction across 20 repeats
        consensus_pred = np.mean(model_oof_preds[m_id], axis=0)
        pooled_res = y - consensus_pred
        pooled_rmse = np.sqrt(np.mean(pooled_res**2))
        pooled_mae = np.mean(np.abs(pooled_res))
        pooled_r2 = 1.0 - (np.sum(pooled_res**2) / np.sum((y - np.mean(y))**2))
        pooled_r, _ = stats.pearsonr(y, consensus_pred)
        calib_slope, calib_intercept, _, _, _ = stats.linregress(consensus_pred, y)
        
        rec = {
            'outcome_name': outcome_key,
            'model_id': m_id,
            'model_description': m_cfg['desc'],
            'repeat_mean_rmse': round(np.mean(rmses), 4),
            'repeat_sd_rmse': round(np.std(rmses, ddof=1), 4),
            'repeat_mean_mae': round(np.mean(maes), 4),
            'repeat_sd_mae': round(np.std(maes, ddof=1), 4),
            'repeat_mean_r2': round(np.mean(r2s), 4),
            'repeat_sd_r2': round(np.std(r2s, ddof=1), 4),
            'repeat_mean_pearson_r': round(np.mean(pearsons), 4),
            'delta_rmse_vs_m1': round(np.mean(rmses) - m1_rep_rmse, 4),
            'delta_r2_vs_m1': round(np.mean(r2s) - m1_rep_r2, 4),
            'pooled_oof_rmse': round(pooled_rmse, 4),
            'pooled_oof_mae': round(pooled_mae, 4),
            'pooled_oof_r2': round(pooled_r2, 4),
            'pooled_oof_pearson_r': round(pooled_r, 4),
            'calibration_slope': round(calib_slope, 4),
            'calibration_intercept': round(calib_intercept, 4)
        }
        all_tx_records.append(rec)
        print(f"{m_id:<22} | Repeat RMSE: {rec['repeat_mean_rmse']:.3f} +/- {rec['repeat_sd_rmse']:.3f} | R2: {rec['repeat_mean_r2']:.3f} | Delta R2 vs M1: {rec['delta_r2_vs_m1']:+.3f}")

df_tx_comp = pd.DataFrame(all_tx_records)
df_tx_comp.to_csv(os.path.join(OUTPUT_DIR, 'transcriptomic_model_comparison.csv'), index=False)
print("\nSaved transcriptomic_model_comparison.csv successfully.")
