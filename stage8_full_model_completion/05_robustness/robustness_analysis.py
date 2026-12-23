"""
Robustness and Sensitivity Analysis Pipeline
Evaluates model stability across:
1. Regularization strengths (alpha sweep)
2. Feature ablation configurations (Group/Sex only, M1, M1+Weight, M1+Interaction, OLS)
3. PCA component counts (k in 1..10) for transcriptomic models
4. Cross-validation schemes (20x5, 10x5, 5x5, Leave-One-Animal-Out / LOOCV)
"""

import sys
import os
import json
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge, LinearRegression
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold, LeaveOneOut
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from scipy.stats import pearsonr

OUTPUT_DIR = "stage8_full_model_completion/05_robustness"
os.makedirs(OUTPUT_DIR, exist_ok=True)

CANONICAL_SEEDS = [
    42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
    111, 222, 333, 444, 555, 666, 777, 888, 999, 1234
]

# 1. Load Data
ac = pd.read_csv('data/processed/analysis_cohort.csv')
ac['animal_bid'] = ac['animal_bid'].astype(str)
pv = pd.read_csv('data/processed/phenotype_validated.csv')
pv['animal_bid'] = pv['animal_bid'].astype(str)

eligible = ac[ac['eligible_30_animal_outcome_cohort'] == 1].copy()
cols_to_add = [c for c in pv.columns if c not in eligible.columns or c == 'animal_bid']
pheno = eligible.merge(pv[cols_to_add], on='animal_bid').reset_index(drop=True)
bids = pheno['animal_bid'].tolist()
n_animals = len(pheno)

strata = pheno['training_group'] + '_' + pheno['sex']

# Load expression matrices
tissues = ['SKMGN', 'SKMVL', 'WATSC', 'BAT']
expr = {}
for t in tissues:
    fpath = f'data/processed/{t}_normalized_expression.parquet'
    if os.path.exists(fpath):
        df = pd.read_parquet(fpath)
        df.index = df.index.astype(str)
        expr[t] = df.loc[bids].copy()

# Feature extraction helper
def get_features(df, target_col, baseline_col, config="M1"):
    X_dict = {}
    # Groups: 4w, 8w (Control is reference)
    X_dict['group_4w'] = (df['training_group'] == '4w').astype(float).values
    X_dict['group_8w'] = (df['training_group'] == '8w').astype(float).values
    X_dict['sex_Male'] = (df['sex'] == 'Male').astype(float).values
    
    if config == "Group_Sex_Only":
        return pd.DataFrame(X_dict)
    
    X_dict['baseline_outcome'] = df[baseline_col].values
    
    if config == "M1":
        return pd.DataFrame(X_dict)
    elif config == "M1_Weight":
        # check baseline body weight column
        bw_col = [c for c in df.columns if 'weight' in c.lower() and 'baseline' in c.lower()]
        if bw_col:
            X_dict['baseline_weight'] = df[bw_col[0]].values
        else:
            X_dict['baseline_weight'] = np.zeros(len(df))
        return pd.DataFrame(X_dict)
    elif config == "M1_Interaction":
        X_dict['sex_x_4w'] = X_dict['sex_Male'] * X_dict['group_4w']
        X_dict['sex_x_8w'] = X_dict['sex_Male'] * X_dict['group_8w']
        return pd.DataFrame(X_dict)
    else:
        return pd.DataFrame(X_dict)

def evaluate_cv(X, y, model, cv_splits, compute_correlation=True):
    repeat_rmses = []
    repeat_r2s = []
    repeat_maes = []
    repeat_pearsons = []
    
    all_y_true = []
    all_y_pred = []
    
    for split in cv_splits:
        split_y_true = []
        split_y_pred = []
        for train_idx, test_idx in split:
            X_train, X_test = X[train_idx], X[test_idx]
            y_train, y_test = y[train_idx], y[test_idx]
            
            scaler = StandardScaler()
            X_train_sc = scaler.fit_transform(X_train)
            X_test_sc = scaler.transform(X_test)
            
            model.fit(X_train_sc, y_train)
            preds = model.predict(X_test_sc)
            
            split_y_true.extend(y_test)
            split_y_pred.extend(preds)
            all_y_true.extend(y_test)
            all_y_pred.extend(preds)
            
        r_rmse = np.sqrt(mean_squared_error(split_y_true, split_y_pred))
        r_r2 = r2_score(split_y_true, split_y_pred)
        r_mae = mean_absolute_error(split_y_true, split_y_pred)
        repeat_rmses.append(r_rmse)
        repeat_r2s.append(r_r2)
        repeat_maes.append(r_mae)
        if compute_correlation and np.std(split_y_pred) > 1e-8:
            r_corr, _ = pearsonr(split_y_true, split_y_pred)
            repeat_pearsons.append(r_corr)
        else:
            repeat_pearsons.append(0.0)
            
    pooled_rmse = np.sqrt(mean_squared_error(all_y_true, all_y_pred))
    pooled_r2 = r2_score(all_y_true, all_y_pred)
    pooled_mae = mean_absolute_error(all_y_true, all_y_pred)
    pooled_corr, _ = pearsonr(all_y_true, all_y_pred) if np.std(all_y_pred) > 1e-8 else (0.0, 1.0)
    
    return {
        'repeat_mean_rmse': np.mean(repeat_rmses),
        'repeat_sd_rmse': np.std(repeat_rmses),
        'repeat_mean_r2': np.mean(repeat_r2s),
        'repeat_sd_r2': np.std(repeat_r2s),
        'repeat_mean_mae': np.mean(repeat_maes),
        'repeat_sd_mae': np.std(repeat_maes),
        'repeat_mean_r': np.mean(repeat_pearsons),
        'repeat_sd_r': np.std(repeat_pearsons),
        'pooled_rmse': pooled_rmse,
        'pooled_r2': pooled_r2,
        'pooled_mae': pooled_mae,
        'pooled_r': pooled_corr,
        'n_splits': len(cv_splits),
        'n_folds_total': sum(len(s) for s in cv_splits)
    }

print("Running Robustness and Sensitivity Suite...")

results = []

targets = [
    ('vo2_max_change_verified', 'vo2_max_baseline', 'Delta_VO2max'),
    ('pct_body_fat_change_verified', 'pct_body_fat_baseline', 'Delta_Pct_Body_Fat')
]

# Generate standard splits for 20x, 10x, 5x
splits_20x = []
for s in CANONICAL_SEEDS:
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=s)
    splits_20x.append(list(skf.split(pheno, strata)))

splits_10x = splits_20x[:10]
splits_5x = splits_20x[:5]

# LOOCV split
loo = LeaveOneOut()
splits_loocv = [list(loo.split(pheno))]

for target_col, baseline_col, target_label in targets:
    y = pheno[target_col].values
    
    # 1. Regularization Sensitivity (Alpha sweep on M1)
    alphas = [0.001, 0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0, 50.0, 100.0]
    X_m1 = get_features(pheno, target_col, baseline_col, "M1").values
    for alpha in alphas:
        res = evaluate_cv(X_m1, y, Ridge(alpha=alpha), splits_20x)
        res.update({
            'target': target_label,
            'category': 'regularization_sensitivity',
            'model_variant': f'Ridge_alpha_{alpha}',
            'alpha': alpha,
            'features': 'M1',
            'cv_scheme': '20x5_CV'
        })
        results.append(res)
        
    # OLS baseline (alpha = 0)
    res_ols = evaluate_cv(X_m1, y, LinearRegression(), splits_20x)
    res_ols.update({
        'target': target_label,
        'category': 'regularization_sensitivity',
        'model_variant': 'OLS_LinearRegression',
        'alpha': 0.0,
        'features': 'M1',
        'cv_scheme': '20x5_CV'
    })
    results.append(res_ols)
    
    # 2. Feature Ablation / Permutations
    feature_configs = ['Group_Sex_Only', 'M1', 'M1_Weight', 'M1_Interaction']
    best_alpha = 1.0 if target_label == 'Delta_VO2max' else 0.5
    for fc in feature_configs:
        X_fc = get_features(pheno, target_col, baseline_col, fc).values
        for a in [1.0, best_alpha]:
            if fc == 'M1' and a == 1.0:
                continue # already in alpha sweep
            res = evaluate_cv(X_fc, y, Ridge(alpha=a), splits_20x)
            res.update({
                'target': target_label,
                'category': 'feature_ablation',
                'model_variant': f'{fc}_alpha_{a}',
                'alpha': a,
                'features': fc,
                'cv_scheme': '20x5_CV'
            })
            results.append(res)
            
    # 3. CV Scheme Sensitivity (M1 with alpha=1.0)
    cv_schemes = [
        ('20x5_CV', splits_20x),
        ('10x5_CV', splits_10x),
        ('5x5_CV', splits_5x),
        ('LOOCV_Sensitivity', splits_loocv)
    ]
    for cv_name, cv_split in cv_schemes:
        res = evaluate_cv(X_m1, y, Ridge(alpha=1.0), cv_split)
        res.update({
            'target': target_label,
            'category': 'cv_scheme_sensitivity',
            'model_variant': f'M1_alpha_1.0_{cv_name}',
            'alpha': 1.0,
            'features': 'M1',
            'cv_scheme': cv_name
        })
        results.append(res)
        
    # 4. PCA Component Count Sensitivity for Transcriptomic Models
    if 'SKMGN' in expr:
        gene_data = expr['SKMGN'].values
        for k in [1, 2, 3, 4, 5, 8, 10]:
            repeat_rmses = []
            repeat_r2s = []
            repeat_maes = []
            repeat_pearsons = []
            all_y_true = []
            all_y_pred = []
            
            for split in splits_20x:
                split_y_true = []
                split_y_pred = []
                for train_idx, test_idx in split:
                    X_tr_base, X_te_base = X_m1[train_idx], X_m1[test_idx]
                    G_tr, G_te = gene_data[train_idx], gene_data[test_idx]
                    y_tr, y_te = y[train_idx], y[test_idx]
                    
                    # Training-only gene filter: top 2000 IQR
                    gene_iqrs = np.percentile(G_tr, 75, axis=0) - np.percentile(G_tr, 25, axis=0)
                    top_idx = np.argsort(gene_iqrs)[-2000:]
                    G_tr_top = G_tr[:, top_idx]
                    G_te_top = G_te[:, top_idx]
                    
                    # PCA on top genes
                    pca = PCA(n_components=k, random_state=42)
                    G_tr_pca = pca.fit_transform(G_tr_top)
                    G_te_pca = pca.transform(G_te_top)
                    
                    # Combine base features + PCA features
                    X_tr_comb = np.hstack([X_tr_base, G_tr_pca])
                    X_te_comb = np.hstack([X_te_base, G_te_pca])
                    
                    scaler = StandardScaler()
                    X_tr_sc = scaler.fit_transform(X_tr_comb)
                    X_te_sc = scaler.transform(X_te_comb)
                    
                    model = Ridge(alpha=10.0)
                    model.fit(X_tr_sc, y_tr)
                    preds = model.predict(X_te_sc)
                    
                    split_y_true.extend(y_te)
                    split_y_pred.extend(preds)
                    all_y_true.extend(y_te)
                    all_y_pred.extend(preds)
                    
                repeat_rmses.append(np.sqrt(mean_squared_error(split_y_true, split_y_pred)))
                repeat_r2s.append(r2_score(split_y_true, split_y_pred))
                repeat_maes.append(mean_absolute_error(split_y_true, split_y_pred))
                if np.std(split_y_pred) > 1e-8:
                    r_corr, _ = pearsonr(split_y_true, split_y_pred)
                    repeat_pearsons.append(r_corr)
                else:
                    repeat_pearsons.append(0.0)
                    
            p_rmse = np.sqrt(mean_squared_error(all_y_true, all_y_pred))
            p_r2 = r2_score(all_y_true, all_y_pred)
            p_mae = mean_absolute_error(all_y_true, all_y_pred)
            p_corr, _ = pearsonr(all_y_true, all_y_pred) if np.std(all_y_pred) > 1e-8 else (0.0, 1.0)
            
            results.append({
                'target': target_label,
                'category': 'pca_dimension_sensitivity',
                'model_variant': f'SKMGN_PCA_{k}_Ridge_10.0',
                'alpha': 10.0,
                'features': f'M1 + SKMGN_PCA_{k}',
                'cv_scheme': '20x5_CV',
                'repeat_mean_rmse': np.mean(repeat_rmses),
                'repeat_sd_rmse': np.std(repeat_rmses),
                'repeat_mean_r2': np.mean(repeat_r2s),
                'repeat_sd_r2': np.std(repeat_r2s),
                'repeat_mean_mae': np.mean(repeat_maes),
                'repeat_sd_mae': np.std(repeat_maes),
                'repeat_mean_r': np.mean(repeat_pearsons),
                'repeat_sd_r': np.std(repeat_pearsons),
                'pooled_rmse': p_rmse,
                'pooled_r2': p_r2,
                'pooled_mae': p_mae,
                'pooled_r': p_corr,
                'n_splits': len(splits_20x),
                'n_folds_total': 100
            })

df_res = pd.DataFrame(results)
out_csv = os.path.join(OUTPUT_DIR, "robustness_results.csv")
df_res.to_csv(out_csv, index=False)
print(f"Robustness analysis complete. {len(df_res)} configurations evaluated. Saved to {out_csv}")
