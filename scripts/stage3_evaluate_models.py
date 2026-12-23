"""
Stage 3: Exploratory Modeling, Statistical Evaluation, and Robustness Analysis
MoTrPAC Rat Cohort (Adult 6-month endurance training study)

Evaluates Models M1-M4 across primary (delta_vo2max), secondary (delta_pct_body_fat),
and exploratory (delta_pct_lean_mass) outcomes using repeated stratified 5-fold cross-validation.
Zero data leakage: all scalers, PCA, and model fits occur strictly inside training folds.
"""

import os
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import Ridge, ElasticNet
from sklearn.cross_decomposition import PLSRegression
from scipy.stats import pearsonr, spearmanr, wilcoxon

# Ensure reproducibility
RANDOM_SEEDS = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
                111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]
N_SPLITS = 5

def load_data():
    cohort_path = 'data/processed/analysis_cohort.csv'
    pheno_path = 'data/processed/phenotype_validated.csv'
    
    cohort = pd.read_csv(cohort_path)
    pheno = pd.read_csv(pheno_path)
    
    # Filter to eligible 30 animals
    cohort['animal_bid'] = cohort['animal_bid'].astype(str)
    pheno['animal_bid'] = pheno['animal_bid'].astype(str)
    
    eligible = cohort[cohort['eligible_30_animal_outcome_cohort'] == 1].copy()
    bids = eligible['animal_bid'].tolist()
    
    # Merge phenotype data if needed for lean mass or other columns
    cols_to_use = [c for c in pheno.columns if c not in eligible.columns or c == 'animal_bid']
    eligible = eligible.merge(pheno[cols_to_use], on='animal_bid')
    eligible.index = eligible['animal_bid']
    
    # Load expression matrices
    tissues = ['SKMGN', 'SKMVL', 'WATSC', 'BAT']
    expr = {}
    for t in tissues:
        p = f'data/processed/{t}_normalized_expression.parquet'
        df = pd.read_parquet(p)
        df.index = df.index.astype(str)
        # Align to the 30 animals
        expr[t] = df.loc[bids].copy()
        
    return eligible, expr

def compute_metrics(y_true, y_pred):
    residuals = y_true - y_pred
    rmse = np.sqrt(np.mean(residuals ** 2))
    mae = np.mean(np.abs(residuals))
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    
    # Correlation
    if np.std(y_pred) > 1e-9 and np.std(y_true) > 1e-9:
        r_val, _ = pearsonr(y_true, y_pred)
        rho_val, _ = spearmanr(y_true, y_pred)
    else:
        r_val, rho_val = 0.0, 0.0
        
    return {
        'rmse': rmse,
        'mae': mae,
        'r2': r2,
        'pearson_r': r_val,
        'spearman_rho': rho_val
    }

def run_evaluation():
    print("=== STAGE 3: EXPLORATORY MODELING & STATISTICAL EVALUATION ===")
    os.makedirs('results', exist_ok=True)
    
    eligible, expr = load_data()
    n_animals = len(eligible)
    print(f"Loaded {n_animals} eligible animals across 4 tissues.")
    
    # Define outcomes
    outcomes = {
        'delta_vo2max': {
            'col': 'vo2_max_change_verified',
            'baseline_col': 'vo2_max_baseline',
            'units': 'mL/kg/min'
        },
        'delta_pct_body_fat': {
            'col': 'pct_body_fat_change_verified',
            'baseline_col': 'pct_body_fat_baseline',
            'units': 'percentage points'
        },
        'delta_pct_lean_mass': {
            'col': 'pct_body_lean_change_verified',
            'baseline_col': 'pct_body_lean_baseline',
            'units': 'percentage points'
        }
    }
    
    # Create design matrix for baseline covariates
    # Groups: control (ref), 4w, 8w
    group_4w = (eligible['training_group'] == '4w').astype(float).values
    group_8w = (eligible['training_group'] == '8w').astype(float).values
    sex_male = (eligible['sex'] == 'male').astype(float).values
    
    # Stratification label: group x sex (6 strata, exactly 5 animals per stratum)
    strata = eligible['training_group'] + '_' + eligible['sex']
    
    all_predictions = []
    comparison_records = []
    
    for outcome_name, out_info in outcomes.items():
        y = eligible[out_info['col']].values
        baseline_val = eligible[out_info['baseline_col']].values
        print(f"\n--- Evaluating Outcome: {outcome_name} ({out_info['units']}) ---")
        
        # Define model configurations
        # Model dictionary: name -> description
        model_names = [
            'Null',
            'M1',
            'M1_nobaseline',
            'M2a_SKMGN',
            'M2b_SKMVL',
            'M3a_WATSC',
            'M3b_BAT',
            'M4a_SKMGN_WATSC',
            'M4b_SKMVL_WATSC',
            'M4c_SKMGN_BAT',
            'M4d_SKMVL_BAT'
        ]
        
        # Track out-of-fold predictions per model across all repeats
        # We will store one prediction per animal per repeat
        repeat_metrics = {m: [] for m in model_names}
        
        for repeat_idx, seed in enumerate(RANDOM_SEEDS):
            skf = StratifiedKFold(n_splits=N_SPLITS, shuffle=True, random_state=seed)
            
            oof_preds = {m: np.zeros(n_animals) for m in model_names}
            
            for fold_idx, (train_idx, test_idx) in enumerate(skf.split(eligible, strata)):
                y_train, y_test = y[train_idx], y[test_idx]
                
                # 1. Null Model (mean predictor)
                oof_preds['Null'][test_idx] = np.mean(y_train)
                
                # Covariates matrices
                # Standardize continuous baseline outcome within training fold
                scaler_base = StandardScaler()
                base_train = scaler_base.fit_transform(baseline_val[train_idx].reshape(-1, 1))
                base_test = scaler_base.transform(baseline_val[test_idx].reshape(-1, 1))
                
                # M1: group_4w, group_8w, sex_male, baseline_val
                X_cov_train = np.column_stack([group_4w[train_idx], group_8w[train_idx], sex_male[train_idx], base_train])
                X_cov_test = np.column_stack([group_4w[test_idx], group_8w[test_idx], sex_male[test_idx], base_test])
                
                # M1_nobaseline: group_4w, group_8w, sex_male (sensitivity)
                X_nobase_train = np.column_stack([group_4w[train_idx], group_8w[train_idx], sex_male[train_idx]])
                X_nobase_test = np.column_stack([group_4w[test_idx], group_8w[test_idx], sex_male[test_idx]])
                
                # Fit M1
                clf_m1 = Ridge(alpha=1.0)
                clf_m1.fit(X_cov_train, y_train)
                oof_preds['M1'][test_idx] = clf_m1.predict(X_cov_test)
                
                # Fit M1_nobaseline
                clf_m1_no = Ridge(alpha=1.0)
                clf_m1_no.fit(X_nobase_train, y_train)
                oof_preds['M1_nobaseline'][test_idx] = clf_m1_no.predict(X_nobase_test)
                
                # Process Tissues strictly within fold (StandardScaler + PCA(n_components=2))
                tissue_pcs_train = {}
                tissue_pcs_test = {}
                for t in ['SKMGN', 'SKMVL', 'WATSC', 'BAT']:
                    expr_df = expr[t].values
                    scaler_expr = StandardScaler()
                    expr_tr_scaled = scaler_expr.fit_transform(expr_df[train_idx])
                    expr_te_scaled = scaler_expr.transform(expr_df[test_idx])
                    
                    pca = PCA(n_components=2, random_state=seed)
                    tissue_pcs_train[t] = pca.fit_transform(expr_tr_scaled)
                    tissue_pcs_test[t] = pca.transform(expr_te_scaled)
                    
                # Single tissue models: M2a (SKMGN), M2b (SKMVL), M3a (WATSC), M3b (BAT)
                for t_name, m_name in [('SKMGN', 'M2a_SKMGN'), ('SKMVL', 'M2b_SKMVL'),
                                       ('WATSC', 'M3a_WATSC'), ('BAT', 'M3b_BAT')]:
                    X_tr = np.column_stack([X_cov_train, tissue_pcs_train[t_name]])
                    X_te = np.column_stack([X_cov_test, tissue_pcs_test[t_name]])
                    clf = Ridge(alpha=10.0)
                    clf.fit(X_tr, y_train)
                    oof_preds[m_name][test_idx] = clf.predict(X_te)
                    
                # Paired tissue models: M4a, M4b, M4c, M4d
                paired_configs = [
                    ('M4a_SKMGN_WATSC', 'SKMGN', 'WATSC'),
                    ('M4b_SKMVL_WATSC', 'SKMVL', 'WATSC'),
                    ('M4c_SKMGN_BAT', 'SKMGN', 'BAT'),
                    ('M4d_SKMVL_BAT', 'SKMVL', 'BAT')
                ]
                for m_name, t1, t2 in paired_configs:
                    X_tr = np.column_stack([X_cov_train, tissue_pcs_train[t1], tissue_pcs_train[t2]])
                    X_te = np.column_stack([X_cov_test, tissue_pcs_test[t1], tissue_pcs_test[t2]])
                    clf = Ridge(alpha=20.0)
                    clf.fit(X_tr, y_train)
                    oof_preds[m_name][test_idx] = clf.predict(X_te)
                    
                # Save fold-level animal predictions
                for m in model_names:
                    for i_test, orig_idx in enumerate(test_idx):
                        all_predictions.append({
                            'outcome_name': outcome_name,
                            'model_name': m,
                            'repeat_id': repeat_idx + 1,
                            'fold_id': fold_idx + 1,
                            'animal_bid': eligible.iloc[orig_idx]['animal_bid'],
                            'training_group': eligible.iloc[orig_idx]['training_group'],
                            'sex': eligible.iloc[orig_idx]['sex'],
                            'y_true': y[orig_idx],
                            'y_pred': oof_preds[m][orig_idx]
                        })
                        
            # Record repeat-level metrics
            for m in model_names:
                met = compute_metrics(y, oof_preds[m])
                repeat_metrics[m].append(met)
                
        # Aggregate across repeats for this outcome
        for m in model_names:
            rmses = [r['rmse'] for r in repeat_metrics[m]]
            maes = [r['mae'] for r in repeat_metrics[m]]
            r2s = [r['r2'] for r in repeat_metrics[m]]
            pearsons = [r['pearson_r'] for r in repeat_metrics[m]]
            spearmans = [r['spearman_rho'] for r in repeat_metrics[m]]
            
            comparison_records.append({
                'outcome_name': outcome_name,
                'model_name': m,
                'mean_rmse': np.mean(rmses),
                'sd_rmse': np.std(rmses),
                'median_rmse': np.median(rmses),
                'q25_rmse': np.percentile(rmses, 25),
                'q75_rmse': np.percentile(rmses, 75),
                'mean_mae': np.mean(maes),
                'sd_mae': np.std(maes),
                'mean_r2': np.mean(r2s),
                'sd_r2': np.std(r2s),
                'median_r2': np.median(r2s),
                'mean_pearson_r': np.mean(pearsons),
                'mean_spearman_rho': np.mean(spearmans)
            })
            print(f"  {m:18s} | RMSE: {np.mean(rmses):6.3f} +/- {np.std(rmses):5.3f} | R2: {np.mean(r2s):6.3f} +/- {np.std(r2s):5.3f} | Pearson: {np.mean(pearsons):6.3f}")

    df_comp = pd.DataFrame(comparison_records)
    df_comp.to_csv('results/model_comparison.csv', index=False)
    print("\nSaved results/model_comparison.csv")
    
    df_preds = pd.DataFrame(all_predictions)
    df_preds.to_csv('results/out_of_fold_predictions.csv', index=False)
    print("Saved results/out_of_fold_predictions.csv")
    
    # Paired differences analysis relative to M1
    paired_diff_records = []
    for outcome_name in outcomes.keys():
        sub_preds = df_preds[df_preds['outcome_name'] == outcome_name]
        m1_preds = sub_preds[sub_preds['model_name'] == 'M1'].set_index(['repeat_id', 'fold_id', 'animal_bid'])['y_pred']
        
        for m in [m for m in model_names if m not in ['Null', 'M1']]:
            other_preds = sub_preds[sub_preds['model_name'] == m].set_index(['repeat_id', 'fold_id', 'animal_bid'])['y_pred']
            y_true_s = sub_preds[sub_preds['model_name'] == m].set_index(['repeat_id', 'fold_id', 'animal_bid'])['y_true']
            
            # Compute per-repeat paired difference
            diff_rmses = []
            diff_r2s = []
            for r in range(1, len(RANDOM_SEEDS) + 1):
                idx_r = (r,)
                y_tr_r = y_true_s.loc[idx_r].values
                m1_p_r = m1_preds.loc[idx_r].values
                oth_p_r = other_preds.loc[idx_r].values
                
                rmse_m1 = np.sqrt(np.mean((y_tr_r - m1_p_r) ** 2))
                rmse_oth = np.sqrt(np.mean((y_tr_r - oth_p_r) ** 2))
                diff_rmses.append(rmse_oth - rmse_m1)
                
                ss_tot = np.sum((y_tr_r - np.mean(y_tr_r))**2)
                r2_m1 = 1.0 - np.sum((y_tr_r - m1_p_r)**2) / ss_tot
                r2_oth = 1.0 - np.sum((y_tr_r - oth_p_r)**2) / ss_tot
                diff_r2s.append(r2_oth - r2_m1)
                
            # Wilcoxon signed rank test
            try:
                stat_w, p_w = wilcoxon(diff_rmses)
            except Exception:
                stat_w, p_w = np.nan, 1.0
                
            paired_diff_records.append({
                'outcome_name': outcome_name,
                'comparison_model': m,
                'reference_model': 'M1',
                'mean_delta_rmse': np.mean(diff_rmses),
                'sd_delta_rmse': np.std(diff_rmses),
                'mean_delta_r2': np.mean(diff_r2s),
                'sd_delta_r2': np.std(diff_r2s),
                'wilcoxon_stat': stat_w,
                'wilcoxon_p_value': p_w
            })
            
    df_paired = pd.DataFrame(paired_diff_records)
    df_paired.to_csv('results/paired_model_differences.csv', index=False)
    print("Saved results/paired_model_differences.csv")

def run_permutation_analysis(n_perms=200):
    print(f"\n--- Running Permutation Benchmark ({n_perms} iterations) ---")
    eligible, expr = load_data()
    y_true = eligible['vo2_max_change_verified'].values
    baseline_val = eligible['vo2_max_baseline'].values
    group_4w = (eligible['training_group'] == '4w').astype(float).values
    group_8w = (eligible['training_group'] == '8w').astype(float).values
    sex_male = (eligible['sex'] == 'male').astype(float).values
    strata = eligible['training_group'] + '_' + eligible['sex']
    
    seed = 42
    skf = StratifiedKFold(n_splits=N_SPLITS, shuffle=True, random_state=seed)
    
    # Models to test in permutation: M1 and M4a_SKMGN_WATSC
    perm_records = []
    rng = np.random.RandomState(42)
    
    for perm_idx in range(n_perms):
        # Permute outcome labels within strata or across animals
        # Null hypothesis: no association between predictors and individual outcome
        y_perm = rng.permutation(y_true)
        
        oof_m1 = np.zeros(len(y_true))
        oof_m4a = np.zeros(len(y_true))
        
        for train_idx, test_idx in skf.split(eligible, strata):
            y_tr, y_te = y_perm[train_idx], y_perm[test_idx]
            
            # Covariates
            scaler_base = StandardScaler()
            base_train = scaler_base.fit_transform(baseline_val[train_idx].reshape(-1, 1))
            base_test = scaler_base.transform(baseline_val[test_idx].reshape(-1, 1))
            X_cov_train = np.column_stack([group_4w[train_idx], group_8w[train_idx], sex_male[train_idx], base_train])
            X_cov_test = np.column_stack([group_4w[test_idx], group_8w[test_idx], sex_male[test_idx], base_test])
            
            clf_m1 = Ridge(alpha=1.0)
            clf_m1.fit(X_cov_train, y_tr)
            oof_m1[test_idx] = clf_m1.predict(X_cov_test)
            
            # Tissue PCs
            pcs_tr = []
            pcs_te = []
            for t in ['SKMGN', 'WATSC']:
                scaler = StandardScaler()
                tr_s = scaler.fit_transform(expr[t].values[train_idx])
                te_s = scaler.transform(expr[t].values[test_idx])
                pca = PCA(n_components=2, random_state=seed)
                pcs_tr.append(pca.fit_transform(tr_s))
                pcs_te.append(pca.transform(te_s))
                
            X_m4_tr = np.column_stack([X_cov_train] + pcs_tr)
            X_m4_te = np.column_stack([X_cov_test] + pcs_te)
            clf_m4 = Ridge(alpha=20.0)
            clf_m4.fit(X_m4_tr, y_tr)
            oof_m4a[test_idx] = clf_m4.predict(X_m4_te)
            
        met_m1 = compute_metrics(y_perm, oof_m1)
        met_m4a = compute_metrics(y_perm, oof_m4a)
        
        perm_records.append({
            'perm_idx': perm_idx + 1,
            'outcome': 'delta_vo2max',
            'm1_rmse': met_m1['rmse'],
            'm1_r2': met_m1['r2'],
            'm4a_rmse': met_m4a['rmse'],
            'm4a_r2': met_m4a['r2']
        })
        
    df_perm = pd.DataFrame(perm_records)
    df_perm.to_csv('results/permutation_results.csv', index=False)
    print("Saved results/permutation_results.csv")

def run_feature_stability_analysis():
    print("\n--- Running Feature Selection Stability Analysis ---")
    eligible, expr = load_data()
    y = eligible['vo2_max_change_verified'].values
    strata = eligible['training_group'] + '_' + eligible['sex']
    
    # We test feature selection stability on SKMGN expression using ElasticNet
    skmgn_data = expr['SKMGN'].values
    gene_ids = expr['SKMGN'].columns.values
    
    selected_features_per_fold = []
    
    for seed in RANDOM_SEEDS[:5]:  # 5 repeats = 25 folds
        skf = StratifiedKFold(n_splits=N_SPLITS, shuffle=True, random_state=seed)
        for fold_idx, (train_idx, test_idx) in enumerate(skf.split(eligible, strata)):
            scaler = StandardScaler()
            X_tr = scaler.fit_transform(skmgn_data[train_idx])
            y_tr = y[train_idx]
            
            # Fit ElasticNet
            enet = ElasticNet(alpha=0.5, l1_ratio=0.7, max_iter=2000, random_state=seed)
            enet.fit(X_tr, y_tr)
            
            non_zero_idx = np.where(enet.coef_ != 0)[0]
            selected_genes = set(gene_ids[non_zero_idx])
            selected_features_per_fold.append(selected_genes)
            
    # Pairwise Jaccard similarity
    n_folds = len(selected_features_per_fold)
    jaccards = []
    for i in range(n_folds):
        for j in range(i + 1, n_folds):
            s1 = selected_features_per_fold[i]
            s2 = selected_features_per_fold[j]
            if len(s1 | s2) > 0:
                jaccards.append(len(s1 & s2) / len(s1 | s2))
            else:
                jaccards.append(1.0)
                
    feat_record = [{
        'tissue': 'SKMGN',
        'n_folds_evaluated': n_folds,
        'mean_selected_features': np.mean([len(s) for s in selected_features_per_fold]),
        'sd_selected_features': np.std([len(s) for s in selected_features_per_fold]),
        'mean_jaccard_similarity': np.mean(jaccards) if jaccards else 0.0,
        'median_jaccard_similarity': np.median(jaccards) if jaccards else 0.0,
        'min_jaccard_similarity': np.min(jaccards) if jaccards else 0.0,
        'max_jaccard_similarity': np.max(jaccards) if jaccards else 0.0
    }]
    
    df_feat = pd.DataFrame(feat_record)
    df_feat.to_csv('results/feature_stability.csv', index=False)
    print("Saved results/feature_stability.csv")
    print(f"Mean Jaccard similarity across folds: {np.mean(jaccards):.4f}")

if __name__ == '__main__':
    run_evaluation()
    run_permutation_analysis(n_perms=200)
    run_feature_stability_analysis()
    print("\nStage 3 modeling execution completed successfully!")
