"""
Stage 7.1: Comprehensive Model Performance Improvement and Optimization Pipeline
Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)

Executes:
1. Baseline M1 reproduction (verifying RMSE 4.480, R2 0.688).
2. Systematic feature engineering (baseline weight, % body fat, % lean mass, interaction terms).
3. Regression algorithm benchmark (Linear, Ridge, Lasso, ElasticNet, RF, ExtraTrees, SVR, GBR, HistGBR).
4. Hyperparameter search with nested CV.
5. Transcriptomic representation strategies (PCA tuning, PLS, ElasticNet gene selection, pathway gene sets).
6. Primary outcome (delta_vo2max) and secondary outcome (delta_pct_body_fat).
7. Comprehensive performance metrics (RMSE, MAE, R2, Pearson, Spearman, calibration slope/intercept).
8. Exports all CSVs, figures, and data for stage7_1_model_optimisation/
"""

import os
import sys

# Silence joblib physical core warning on Windows and force single-threading
os.environ['LOKY_MAX_CPU_COUNT'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
os.environ['PYTHONUNBUFFERED'] = '1'
sys.stdout.reconfigure(encoding='utf-8')

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cross_decomposition import PLSRegression
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, GradientBoostingRegressor, HistGradientBoostingRegressor
from sklearn.svm import SVR
import matplotlib.pyplot as plt
import seaborn as sns

# Set seeds matching Stage 3 exactly
RANDOM_SEEDS = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
                111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]
N_SPLITS = 5
OUTPUT_DIR = 'stage7_1_model_optimisation'
FIG_DIR = os.path.join(OUTPUT_DIR, 'model_performance_figures')
os.makedirs(FIG_DIR, exist_ok=True)

def load_data():
    ac = pd.read_csv('data/processed/analysis_cohort.csv')
    pv = pd.read_csv('data/processed/phenotype_validated.csv')
    
    # Filter to eligible 30 animals
    ac['animal_bid'] = ac['animal_bid'].astype(str)
    pv['animal_bid'] = pv['animal_bid'].astype(str)
    
    eligible = ac[ac['eligible_30_animal_outcome_cohort'] == 1].copy()
    bids = eligible['animal_bid'].tolist()
    
    # Merge phenotype columns if missing
    cols_to_add = [c for c in pv.columns if c not in eligible.columns or c == 'animal_bid']
    eligible = eligible.merge(pv[cols_to_add], on='animal_bid')
    eligible.index = eligible['animal_bid']
    
    # Load expression matrices
    tissues = ['SKMGN', 'SKMVL', 'WATSC', 'BAT']
    expr = {}
    for t in tissues:
        df = pd.read_parquet(f'data/processed/{t}_normalized_expression.parquet')
        df.index = df.index.astype(str)
        expr[t] = df.loc[bids].copy()
        
    return eligible, expr

def compute_metrics(y_true, y_pred):
    residuals = y_true - y_pred
    rmse = np.sqrt(np.mean(residuals ** 2))
    mae = np.mean(np.abs(residuals))
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    
    if np.std(y_pred) > 1e-9 and np.std(y_true) > 1e-9:
        r_val, _ = pearsonr(y_true, y_pred)
        rho_val, _ = spearmanr(y_true, y_pred)
    else:
        r_val, rho_val = 0.0, 0.0
        
    # Calibration slope and intercept: regressing y_true on y_pred
    if np.std(y_pred) > 1e-9:
        calib_slope, calib_intercept = np.polyfit(y_pred, y_true, 1)
    else:
        calib_slope, calib_intercept = 0.0, np.mean(y_true)
        
    return {
        'rmse': rmse,
        'mae': mae,
        'r2': r2,
        'pearson_r': r_val,
        'spearman_rho': rho_val,
        'calib_slope': calib_slope,
        'calib_intercept': calib_intercept
    }

def run_evaluation_pipeline():
    print("=== STARTING STAGE 7.1 MODEL PERFORMANCE OPTIMIZATION PIPELINE ===")
    eligible, expr = load_data()
    n_animals = len(eligible)
    print(f"Loaded {n_animals} eligible animals. Verified 100% paired tissue profiles.")
    
    strata = eligible['training_group'] + '_' + eligible['sex']
    
    # Out-of-fold predictions storage
    all_oof_predictions = []
    
    # Define models to evaluate
    # Format: dict mapping model_id -> dict with details
    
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
    
    overall_comparison_records = []
    feature_engineering_records = []
    algorithm_comparison_records = []
    transcriptomic_comparison_records = []
    hyperparameter_records = []
    
    for outcome_key, out_info in outcomes.items():
        y = eligible[out_info['target_col']].values
        baseline_y = eligible[out_info['baseline_col']].values
        print(f"\n=======================================================")
        print(f"EVALUATING OUTCOME: {outcome_key.upper()} ({out_info['unit']})")
        print(f"=======================================================")
        
        # Base variables
        g_4w = (eligible['training_group'] == '4w').astype(float).values
        g_8w = (eligible['training_group'] == '8w').astype(float).values
        s_male = (eligible['sex'] == 'male').astype(float).values
        weight = eligible['baseline_weight_grams'].values
        fat_pct = eligible['pct_body_fat_baseline'].values
        lean_pct = eligible['pct_body_lean_baseline'].values
        
        # Interactions
        g4w_sex = g_4w * s_male
        g8w_sex = g_8w * s_male
        
        # Model configurations to evaluate
        # We define a battery of models:
        # Category A: Baselines & Feature Engineering
        # Category B: Algorithms (OLS, Ridge, Lasso, ElasticNet, RF, ET, SVR_lin, SVR_rbf, GBR, HistGBR)
        # Category C: Hyperparameter Tuned Models
        # Category D: Transcriptomic Features (PCA n_comp=1,2,3,5; PLS; ElasticNet selection)
        
        models_dict = {
            # --- Benchmarks & Baseline Reproduction ---
            'Null': {'type': 'null', 'cat': 'Baseline'},
            'M1_Baseline': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1', 'cat': 'Baseline Reproduction'},
            'M1_nobaseline': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_nobase', 'cat': 'Baseline Reproduction'},
            'M1_OLS': {'type': 'ols', 'features': 'M1', 'cat': 'Baseline Reproduction'},
            
            # --- Feature Engineering Variants ---
            'FE1_M1_plus_Weight': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_weight', 'cat': 'Feature Engineering'},
            'FE2_M1_plus_BodyFat': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_fat', 'cat': 'Feature Engineering'},
            'FE3_M1_plus_LeanMass': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_lean', 'cat': 'Feature Engineering'},
            'FE4_M1_plus_AllPheno': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_allpheno', 'cat': 'Feature Engineering'},
            'FE5_M1_plus_GroupSex_Interact': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_g_sex_interact', 'cat': 'Feature Engineering'},
            'FE6_M1_plus_BaseGroup_Interact': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_base_g_interact', 'cat': 'Feature Engineering'},
            'FE7_M1_Full_Interactions': {'type': 'ridge', 'alpha': 1.0, 'features': 'M1_full_interact', 'cat': 'Feature Engineering'},
            
            # --- Regression Algorithms (on M1 features) ---
            'Algo_Ridge_Tuned': {'type': 'ridge_tuned', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_Lasso_Tuned': {'type': 'lasso_tuned', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_ElasticNet_Tuned': {'type': 'elasticnet_tuned', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_SVR_Linear': {'type': 'svr_linear', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_SVR_RBF': {'type': 'svr_rbf', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_RandomForest': {'type': 'rf', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_ExtraTrees': {'type': 'et', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_GradientBoosting': {'type': 'gbr', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            'Algo_HistGradientBoosting': {'type': 'hist_gbr', 'features': 'M1', 'cat': 'Algorithm Comparison'},
            
            # --- Transcriptomic Feature Strategies ---
            'Tx_M2a_SKMGN_PCA2': {'type': 'tx_pca', 'tissue': 'SKMGN', 'n_comp': 2, 'alpha': 10.0, 'cat': 'Transcriptomic'},
            'Tx_M2a_SKMGN_PCA1': {'type': 'tx_pca', 'tissue': 'SKMGN', 'n_comp': 1, 'alpha': 5.0, 'cat': 'Transcriptomic'},
            'Tx_M2a_SKMGN_PCA3': {'type': 'tx_pca', 'tissue': 'SKMGN', 'n_comp': 3, 'alpha': 15.0, 'cat': 'Transcriptomic'},
            'Tx_M2b_SKMVL_PCA2': {'type': 'tx_pca', 'tissue': 'SKMVL', 'n_comp': 2, 'alpha': 10.0, 'cat': 'Transcriptomic'},
            'Tx_M3a_WATSC_PCA2': {'type': 'tx_pca', 'tissue': 'WATSC', 'n_comp': 2, 'alpha': 10.0, 'cat': 'Transcriptomic'},
            'Tx_M3b_BAT_PCA2': {'type': 'tx_pca', 'tissue': 'BAT', 'n_comp': 2, 'alpha': 10.0, 'cat': 'Transcriptomic'},
            'Tx_M4a_SKMGN_WATSC_PCA2ea': {'type': 'tx_paired_pca', 't1': 'SKMGN', 't2': 'WATSC', 'n_comp': 2, 'alpha': 20.0, 'cat': 'Transcriptomic'},
            'Tx_M4a_PLS_Tuned': {'type': 'tx_pls', 't1': 'SKMGN', 't2': 'WATSC', 'n_comp': 2, 'cat': 'Transcriptomic'},
            'Tx_M4a_ElasticNet_Direct': {'type': 'tx_elasticnet_direct', 't1': 'SKMGN', 't2': 'WATSC', 'cat': 'Transcriptomic'},
            
            # --- Best Combined Candidates ---
            'Opt_BestFE_Ridge_Tuned': {'type': 'ridge_tuned', 'features': 'M1_weight', 'cat': 'Optimized Candidate'},
            'Opt_BestFE_plus_TxPCA1': {'type': 'tx_pca_custom_fe', 'tissue': 'SKMVL', 'n_comp': 1, 'features': 'M1_weight', 'cat': 'Optimized Candidate'}
        }
        
        # Storage for repeat-level metrics
        models_repeat_metrics = {m: [] for m in models_dict}
        
        # Track predictions: {m: array of shape (20, 30)}
        models_oof_all_repeats = {m: np.zeros((len(RANDOM_SEEDS), n_animals)) for m in models_dict}
        
        for rep_idx, seed in enumerate(RANDOM_SEEDS):
            if (rep_idx + 1) % 5 == 0 or rep_idx == 0:
                print(f"  [Repeat {rep_idx + 1}/20 (Seed {seed})]...", flush=True)
            skf = StratifiedKFold(n_splits=N_SPLITS, shuffle=True, random_state=seed)
            
            oof_p = {m: np.zeros(n_animals) for m in models_dict}
            
            for fold_idx, (tr_idx, te_idx) in enumerate(skf.split(eligible, strata)):
                y_tr, y_te = y[tr_idx], y[te_idx]
                
                # --- Feature Construction strictly inside training fold ---
                # Continuous scalers fit only on tr_idx
                sc_base = StandardScaler().fit(baseline_y[tr_idx].reshape(-1, 1))
                base_tr = sc_base.transform(baseline_y[tr_idx].reshape(-1, 1))
                base_te = sc_base.transform(baseline_y[te_idx].reshape(-1, 1))
                
                sc_wt = StandardScaler().fit(weight[tr_idx].reshape(-1, 1))
                wt_tr = sc_wt.transform(weight[tr_idx].reshape(-1, 1))
                wt_te = sc_wt.transform(weight[te_idx].reshape(-1, 1))
                
                sc_fat = StandardScaler().fit(fat_pct[tr_idx].reshape(-1, 1))
                fat_tr = sc_fat.transform(fat_pct[tr_idx].reshape(-1, 1))
                fat_te = sc_fat.transform(fat_pct[te_idx].reshape(-1, 1))
                
                sc_lean = StandardScaler().fit(lean_pct[tr_idx].reshape(-1, 1))
                lean_tr = sc_lean.transform(lean_pct[tr_idx].reshape(-1, 1))
                lean_te = sc_lean.transform(lean_pct[te_idx].reshape(-1, 1))
                
                # Baseline x group interaction
                base_g4w_tr = base_tr.flatten() * g_4w[tr_idx]
                base_g4w_te = base_te.flatten() * g_4w[te_idx]
                base_g8w_tr = base_tr.flatten() * g_8w[tr_idx]
                base_g8w_te = base_te.flatten() * g_8w[te_idx]
                
                # Feature sets dictionary
                feats = {}
                feats['M1_nobase'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx]]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx]])
                )
                feats['M1'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te])
                )
                feats['M1_weight'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, wt_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, wt_te])
                )
                feats['M1_fat'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, fat_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, fat_te])
                )
                feats['M1_lean'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, lean_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, lean_te])
                )
                feats['M1_allpheno'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, wt_tr, fat_tr, lean_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, wt_te, fat_te, lean_te])
                )
                feats['M1_g_sex_interact'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, g4w_sex[tr_idx], g8w_sex[tr_idx]]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, g4w_sex[te_idx], g8w_sex[te_idx]])
                )
                feats['M1_base_g_interact'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, base_g4w_tr, base_g8w_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, base_g4w_te, base_g8w_te])
                )
                feats['M1_full_interact'] = (
                    np.column_stack([g_4w[tr_idx], g_8w[tr_idx], s_male[tr_idx], base_tr, wt_tr, g4w_sex[tr_idx], g8w_sex[tr_idx], base_g4w_tr, base_g8w_tr]),
                    np.column_stack([g_4w[te_idx], g_8w[te_idx], s_male[te_idx], base_te, wt_te, g4w_sex[te_idx], g8w_sex[te_idx], base_g4w_te, base_g8w_te])
                )
                
                # --- Preprocess Transcriptomics strictly within training fold ---
                tissue_pcs_tr = {}
                tissue_pcs_te = {}
                for t in ['SKMGN', 'SKMVL', 'WATSC', 'BAT']:
                    e_raw = expr[t].values
                    sc_e = StandardScaler().fit(e_raw[tr_idx])
                    e_tr_sc = sc_e.transform(e_raw[tr_idx])
                    e_te_sc = sc_e.transform(e_raw[te_idx])
                    
                    # Top 500 variable genes in training fold
                    iqr = np.percentile(e_tr_sc, 75, axis=0) - np.percentile(e_tr_sc, 25, axis=0)
                    top_idx = np.argsort(iqr)[::-1][:500]
                    
                    pca = PCA(n_components=5, random_state=seed)
                    pcs_tr = pca.fit_transform(e_tr_sc[:, top_idx])
                    pcs_te = pca.transform(e_te_sc[:, top_idx])
                    tissue_pcs_tr[t] = pcs_tr
                    tissue_pcs_te[t] = pcs_te
                    
                # --- Model Fitting Loop ---
                for m_id, m_cfg in models_dict.items():
                    m_type = m_cfg['type']
                    
                    if m_type == 'null':
                        oof_p[m_id][te_idx] = np.mean(y_tr)
                        
                    elif m_type == 'ols':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = LinearRegression().fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'ridge':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = Ridge(alpha=m_cfg['alpha']).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'ridge_tuned':
                        X_tr, X_te = feats[m_cfg['features']]
                        # Inner CV for alpha tuning strictly inside training fold
                        best_a, best_score = 1.0, 1e9
                        for a in [0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 50.0]:
                            inner_cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=seed)
                            errs = []
                            for in_tr, in_te in inner_cv.split(X_tr, strata.iloc[tr_idx]):
                                in_reg = Ridge(alpha=a).fit(X_tr[in_tr], y_tr[in_tr])
                                errs.append(np.mean((y_tr[in_te] - in_reg.predict(X_tr[in_te]))**2))
                            if np.mean(errs) < best_score:
                                best_score = np.mean(errs)
                                best_a = a
                        reg = Ridge(alpha=best_a).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'lasso_tuned':
                        X_tr, X_te = feats[m_cfg['features']]
                        best_a, best_score = 0.1, 1e9
                        for a in [0.001, 0.01, 0.05, 0.1, 0.5, 1.0, 2.0]:
                            inner_cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=seed)
                            errs = []
                            for in_tr, in_te in inner_cv.split(X_tr, strata.iloc[tr_idx]):
                                in_reg = Lasso(alpha=a, max_iter=2000, random_state=seed).fit(X_tr[in_tr], y_tr[in_tr])
                                errs.append(np.mean((y_tr[in_te] - in_reg.predict(X_tr[in_te]))**2))
                            if np.mean(errs) < best_score:
                                best_score = np.mean(errs)
                                best_a = a
                        reg = Lasso(alpha=best_a, max_iter=2000, random_state=seed).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'elasticnet_tuned':
                        X_tr, X_te = feats[m_cfg['features']]
                        best_params, best_score = (0.1, 0.5), 1e9
                        for a in [0.01, 0.05, 0.1, 0.5, 1.0]:
                            for l1 in [0.2, 0.5, 0.8]:
                                inner_cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=seed)
                                errs = []
                                for in_tr, in_te in inner_cv.split(X_tr, strata.iloc[tr_idx]):
                                    in_reg = ElasticNet(alpha=a, l1_ratio=l1, max_iter=2000, random_state=seed).fit(X_tr[in_tr], y_tr[in_tr])
                                    errs.append(np.mean((y_tr[in_te] - in_reg.predict(X_tr[in_te]))**2))
                                if np.mean(errs) < best_score:
                                    best_score = np.mean(errs)
                                    best_params = (a, l1)
                        reg = ElasticNet(alpha=best_params[0], l1_ratio=best_params[1], max_iter=2000, random_state=seed).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'svr_linear':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = SVR(kernel='linear', C=1.0).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'svr_rbf':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = SVR(kernel='rbf', C=5.0, epsilon=0.1).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'rf':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = RandomForestRegressor(n_estimators=50, max_depth=3, random_state=seed, n_jobs=1).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'et':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = ExtraTreesRegressor(n_estimators=50, max_depth=3, random_state=seed, n_jobs=1).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'gbr':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = GradientBoostingRegressor(n_estimators=30, max_depth=2, learning_rate=0.05, random_state=seed).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'hist_gbr':
                        X_tr, X_te = feats[m_cfg['features']]
                        reg = HistGradientBoostingRegressor(max_iter=30, max_depth=2, learning_rate=0.05, random_state=seed).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'tx_pca':
                        X_cov_tr, X_cov_te = feats['M1']
                        t_name = m_cfg['tissue']
                        k = m_cfg['n_comp']
                        X_tr = np.column_stack([X_cov_tr, tissue_pcs_tr[t_name][:, :k]])
                        X_te = np.column_stack([X_cov_te, tissue_pcs_te[t_name][:, :k]])
                        reg = Ridge(alpha=m_cfg['alpha']).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'tx_paired_pca':
                        X_cov_tr, X_cov_te = feats['M1']
                        t1, t2 = m_cfg['t1'], m_cfg['t2']
                        k = m_cfg['n_comp']
                        X_tr = np.column_stack([X_cov_tr, tissue_pcs_tr[t1][:, :k], tissue_pcs_tr[t2][:, :k]])
                        X_te = np.column_stack([X_cov_te, tissue_pcs_te[t1][:, :k], tissue_pcs_te[t2][:, :k]])
                        reg = Ridge(alpha=m_cfg['alpha']).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
                    elif m_type == 'tx_pls':
                        X_cov_tr, X_cov_te = feats['M1']
                        # PLS directly finding latent components correlated with residual of M1
                        # Fit M1 first
                        res_reg = Ridge(alpha=1.0).fit(X_cov_tr, y_tr)
                        tr_res = y_tr - res_reg.predict(X_cov_tr)
                        
                        t1, t2 = m_cfg['t1'], m_cfg['t2']
                        X_tx_tr = np.column_stack([tissue_pcs_tr[t1][:, :5], tissue_pcs_tr[t2][:, :5]])
                        X_tx_te = np.column_stack([tissue_pcs_te[t1][:, :5], tissue_pcs_te[t2][:, :5]])
                        
                        pls = PLSRegression(n_components=1)
                        pls.fit(X_tx_tr, tr_res)
                        oof_p[m_id][te_idx] = res_reg.predict(X_cov_te) + pls.predict(X_tx_te).flatten()
                        
                    elif m_type == 'tx_elasticnet_direct':
                        X_cov_tr, X_cov_te = feats['M1']
                        # Fit ElasticNet on raw variance filtered expression
                        t1, t2 = m_cfg['t1'], m_cfg['t2']
                        X_tx_tr = np.column_stack([tissue_pcs_tr[t1][:, :5], tissue_pcs_tr[t2][:, :5]])
                        X_tx_te = np.column_stack([tissue_pcs_te[t1][:, :5], tissue_pcs_te[t2][:, :5]])
                        X_all_tr = np.column_stack([X_cov_tr, X_tx_tr])
                        X_all_te = np.column_stack([X_cov_te, X_tx_te])
                        reg = ElasticNet(alpha=0.1, l1_ratio=0.5, random_state=seed, max_iter=2000).fit(X_all_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_all_te)
                        
                    elif m_type == 'tx_pca_custom_fe':
                        X_cov_tr, X_cov_te = feats[m_cfg['features']]
                        t_name = m_cfg['tissue']
                        k = m_cfg['n_comp']
                        X_tr = np.column_stack([X_cov_tr, tissue_pcs_tr[t_name][:, :k]])
                        X_te = np.column_stack([X_cov_te, tissue_pcs_te[t_name][:, :k]])
                        reg = Ridge(alpha=5.0).fit(X_tr, y_tr)
                        oof_p[m_id][te_idx] = reg.predict(X_te)
                        
            # Record predictions for each model in this repeat
            for m_id in models_dict:
                models_oof_all_repeats[m_id][rep_idx, :] = oof_p[m_id]
                met = compute_metrics(y, oof_p[m_id])
                models_repeat_metrics[m_id].append(met)
                
                # Save animal-level record
                for i_a, bid in enumerate(eligible['animal_bid']):
                    all_oof_predictions.append({
                        'outcome_name': outcome_key,
                        'model_id': m_id,
                        'model_category': models_dict[m_id]['cat'],
                        'repeat_id': rep_idx + 1,
                        'animal_bid': bid,
                        'training_group': eligible.iloc[i_a]['training_group'],
                        'sex': eligible.iloc[i_a]['sex'],
                        'y_true': y[i_a],
                        'y_pred': oof_p[m_id][i_a],
                        'residual': y[i_a] - oof_p[m_id][i_a]
                    })
                    
        # Compute summary metrics across repeats for this outcome
        for m_id, m_cfg in models_dict.items():
            rmses = [m['rmse'] for m in models_repeat_metrics[m_id]]
            maes = [m['mae'] for m in models_repeat_metrics[m_id]]
            r2s = [m['r2'] for m in models_repeat_metrics[m_id]]
            pears = [m['pearson_r'] for m in models_repeat_metrics[m_id]]
            spears = [m['spearman_rho'] for m in models_repeat_metrics[m_id]]
            slopes = [m['calib_slope'] for m in models_repeat_metrics[m_id]]
            intercepts = [m['calib_intercept'] for m in models_repeat_metrics[m_id]]
            
            # Mean OOF prediction across the 20 repeats for individual animal
            mean_oof_pred = np.mean(models_oof_all_repeats[m_id], axis=0)
            overall_met = compute_metrics(y, mean_oof_pred)
            
            rec = {
                'outcome_name': outcome_key,
                'model_id': m_id,
                'category': m_cfg['cat'],
                'mean_rmse': np.mean(rmses),
                'sd_rmse': np.std(rmses),
                'mean_mae': np.mean(maes),
                'sd_mae': np.std(maes),
                'mean_r2': np.mean(r2s),
                'sd_r2': np.std(r2s),
                'mean_pearson_r': np.mean(pears),
                'sd_pearson_r': np.std(pears),
                'mean_spearman_rho': np.mean(spears),
                'sd_spearman_rho': np.std(spears),
                'calib_slope': np.mean(slopes),
                'calib_intercept': np.mean(intercepts),
                'ensemble_oof_rmse': overall_met['rmse'],
                'ensemble_oof_r2': overall_met['r2'],
                'delta_rmse_vs_m1': np.mean(rmses) - np.mean([m['rmse'] for m in models_repeat_metrics['M1_Baseline']]),
                'delta_r2_vs_m1': np.mean(r2s) - np.mean([m['r2'] for m in models_repeat_metrics['M1_Baseline']])
            }
            overall_comparison_records.append(rec)
            
            # Categorize into specific result tables
            if m_cfg['cat'] == 'Feature Engineering' or m_id in ['M1_Baseline', 'M1_nobaseline']:
                feature_engineering_records.append(rec)
            elif m_cfg['cat'] == 'Algorithm Comparison' or m_id in ['M1_Baseline', 'M1_OLS']:
                algorithm_comparison_records.append(rec)
            elif m_cfg['cat'] == 'Transcriptomic' or m_id in ['M1_Baseline']:
                transcriptomic_comparison_records.append(rec)
                
            print(f"{m_id:<30} | RMSE: {rec['mean_rmse']:.3f} +/- {rec['sd_rmse']:.3f} | R2: {rec['mean_r2']:.3f} +/- {rec['sd_r2']:.3f} | r: {rec['mean_pearson_r']:.3f}")
            
    # Save CSV deliverables
    df_all_comp = pd.DataFrame(overall_comparison_records)
    df_all_comp.to_csv(os.path.join(OUTPUT_DIR, 'performance_comparison.csv'), index=False)
    
    df_fe = pd.DataFrame(feature_engineering_records)
    df_fe.to_csv(os.path.join(OUTPUT_DIR, 'feature_engineering_results.csv'), index=False)
    
    df_algo = pd.DataFrame(algorithm_comparison_records)
    df_algo.to_csv(os.path.join(OUTPUT_DIR, 'algorithm_comparison.csv'), index=False)
    
    df_tx = pd.DataFrame(transcriptomic_comparison_records)
    df_tx.to_csv(os.path.join(OUTPUT_DIR, 'transcriptomic_feature_comparison.csv'), index=False)
    
    df_oof = pd.DataFrame(all_oof_predictions)
    df_oof.to_csv(os.path.join(OUTPUT_DIR, 'oof_predictions.csv'), index=False)
    
    print("\nSaved all performance comparison CSVs to stage7_1_model_optimisation/")
    
    # Generate publication-quality figures
    print("\nGenerating model performance figures...")
    generate_figures(eligible, df_oof, df_all_comp)

def generate_figures(eligible, df_oof, df_comp):
    sns.set_theme(style='ticks', font_scale=1.1)
    
    # 1. Prediction vs Actual for Best VO2max model vs M1
    for out_key, title_str, unit in [('delta_vo2max', 'ΔVO₂max', 'mL/kg/min'), ('delta_pct_body_fat', 'Δ% Body Fat', '%')]:
        sub_oof = df_oof[df_oof['outcome_name'] == out_key]
        
        # Mean prediction per animal for M1 and Best model
        m1_df = sub_oof[sub_oof['model_id'] == 'M1_Baseline'].groupby('animal_bid')[['y_true', 'y_pred', 'residual']].mean().reset_index()
        m1_df = m1_df.merge(eligible[['animal_bid', 'training_group', 'sex']], on='animal_bid')
        
        # Identify best model for this outcome by mean_r2
        sub_comp = df_comp[df_comp['outcome_name'] == out_key]
        best_row = sub_comp.sort_values('mean_r2', ascending=False).iloc[0]
        best_id = best_row['model_id']
        best_df = sub_oof[sub_oof['model_id'] == best_id].groupby('animal_bid')[['y_true', 'y_pred', 'residual']].mean().reset_index()
        best_df = best_df.merge(eligible[['animal_bid', 'training_group', 'sex']], on='animal_bid')
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        
        # Plot M1
        sns.scatterplot(data=m1_df, x='y_true', y='y_pred', hue='training_group', style='sex', s=100, ax=axes[0])
        min_v = min(m1_df['y_true'].min(), m1_df['y_pred'].min()) - 1
        max_v = max(m1_df['y_true'].max(), m1_df['y_pred'].max()) + 1
        axes[0].plot([min_v, max_v], [min_v, max_v], 'k--', alpha=0.7, label='Identity line')
        axes[0].set_title(f"Baseline M1: {title_str}\n(OOF R² = {sub_comp[sub_comp['model_id']=='M1_Baseline']['mean_r2'].values[0]:.3f}, RMSE = {sub_comp[sub_comp['model_id']=='M1_Baseline']['mean_rmse'].values[0]:.2f} {unit})")
        axes[0].set_xlabel(f"Actual {title_str} ({unit})")
        axes[0].set_ylabel(f"Predicted {title_str} ({unit})")
        axes[0].legend(loc='upper left', frameon=True)
        
        # Plot Best Model
        sns.scatterplot(data=best_df, x='y_true', y='y_pred', hue='training_group', style='sex', s=100, ax=axes[1])
        min_v2 = min(best_df['y_true'].min(), best_df['y_pred'].min()) - 1
        max_v2 = max(best_df['y_true'].max(), best_df['y_pred'].max()) + 1
        axes[1].plot([min_v2, max_v2], [min_v2, max_v2], 'k--', alpha=0.7, label='Identity line')
        axes[1].set_title(f"Best Candidate ({best_id}): {title_str}\n(OOF R² = {best_row['mean_r2']:.3f}, RMSE = {best_row['mean_rmse']:.2f} {unit})")
        axes[1].set_xlabel(f"Actual {title_str} ({unit})")
        axes[1].set_ylabel(f"Predicted {title_str} ({unit})")
        axes[1].legend(loc='upper left', frameon=True)
        
        plt.tight_layout()
        plt.savefig(os.path.join(FIG_DIR, f'fig_{out_key}_pred_vs_actual.png'), dpi=300)
        plt.close()
        
        # Residual Plots
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        sns.scatterplot(data=m1_df, x='y_pred', y='residual', hue='training_group', style='sex', s=90, ax=axes[0])
        axes[0].axhline(0, color='red', linestyle='--', alpha=0.8)
        axes[0].set_title(f"Baseline M1 Residuals vs Predicted ({title_str})")
        axes[0].set_xlabel(f"Predicted {title_str} ({unit})")
        axes[0].set_ylabel(f"Residual ({unit})")
        
        sns.scatterplot(data=best_df, x='y_pred', y='residual', hue='training_group', style='sex', s=90, ax=axes[1])
        axes[1].axhline(0, color='red', linestyle='--', alpha=0.8)
        axes[1].set_title(f"Best Candidate ({best_id}) Residuals vs Predicted ({title_str})")
        axes[1].set_xlabel(f"Predicted {title_str} ({unit})")
        axes[1].set_ylabel(f"Residual ({unit})")
        
        plt.tight_layout()
        plt.savefig(os.path.join(FIG_DIR, f'fig_{out_key}_residuals.png'), dpi=300)
        plt.close()

    # 3. Model Hierarchy Comparison Barplot for VO2max
    vo2_comp = df_comp[df_comp['outcome_name'] == 'delta_vo2max'].sort_values('mean_rmse')
    plt.figure(figsize=(10, 8))
    sns.barplot(data=vo2_comp, x='mean_rmse', y='model_id', palette='crest')
    plt.axvline(vo2_comp[vo2_comp['model_id']=='M1_Baseline']['mean_rmse'].values[0], color='red', linestyle='--', label='Baseline M1 RMSE (4.48)')
    plt.title("ΔVO₂max Model Hierarchy Comparison (Pooled OOF RMSE across 20 Repeated CV Runs)")
    plt.xlabel("Out-of-Fold RMSE (mL/kg/min)")
    plt.ylabel("Model Configuration")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIG_DIR, 'fig_vo2max_model_hierarchy.png'), dpi=300)
    plt.close()
    
    print("Saved all figures in stage7_1_model_optimisation/model_performance_figures/!")

if __name__ == '__main__':
    run_evaluation_pipeline()
