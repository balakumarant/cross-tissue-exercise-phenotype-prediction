"""
Statistical Validation & Model Comparison Testing Pipeline
Computes:
1. Animal-level paired t-test (N=30, df=29)
2. Wilcoxon signed-rank test (non-parametric)
3. Nadeau-Bengio corrected repeated cross-validation t-test (df=19)
Outputs model_comparison_tests.csv
"""

import os
import numpy as np
import pandas as pd
from scipy.stats import ttest_rel, wilcoxon, t as student_t
from sklearn.linear_model import Ridge, LinearRegression
from sklearn.decomposition import PCA
from sklearn.cross_decomposition import PLSRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import mean_squared_error, r2_score

OUTPUT_DIR = "stage8_full_model_completion/08_statistical_validation"
os.makedirs(OUTPUT_DIR, exist_ok=True)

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

CANONICAL_SEEDS = [
    42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
    111, 222, 333, 444, 555, 666, 777, 888, 999, 1234
]

splits_20x = []
for s in CANONICAL_SEEDS:
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=s)
    splits_20x.append(list(skf.split(pheno, strata)))

def get_base_X(target_col, baseline_col):
    df_X = pd.DataFrame()
    df_X['group_4w'] = (pheno['training_group'] == '4w').astype(float)
    df_X['group_8w'] = (pheno['training_group'] == '8w').astype(float)
    df_X['sex_Male'] = (pheno['sex'] == 'Male').astype(float)
    df_X['baseline'] = pheno[baseline_col].values
    return df_X.values

def run_model_cv(X, y, model_factory):
    # Returns repeat_errors: list of 20 RMSEs, and animal_errors: dict of bid -> list of 20 abs errors
    repeat_rmses = []
    animal_abs_errors = {bid: [] for bid in bids}
    
    for split in splits_20x:
        split_y_true = []
        split_y_pred = []
        for train_idx, test_idx in split:
            X_tr, X_te = X[train_idx], X[test_idx]
            y_tr, y_te = y[train_idx], y[test_idx]
            test_bids = [bids[i] for i in test_idx]
            
            scaler = StandardScaler()
            X_tr_sc = scaler.fit_transform(X_tr)
            X_te_sc = scaler.transform(X_te)
            
            model = model_factory()
            model.fit(X_tr_sc, y_tr)
            preds = model.predict(X_te_sc)
            
            split_y_true.extend(y_te)
            split_y_pred.extend(preds)
            
            for b, yt, yp in zip(test_bids, y_te, preds):
                animal_abs_errors[b].append(np.abs(yt - yp))
                
        repeat_rmses.append(np.sqrt(mean_squared_error(split_y_true, split_y_pred)))
        
    animal_mean_abs_errors = np.array([np.mean(animal_abs_errors[b]) for b in bids])
    return np.array(repeat_rmses), animal_mean_abs_errors

def nadeau_bengio_test(rmse_a, rmse_b, n_train=24, n_test=6, k_repeats=20, n_splits=5):
    # diff = rmse_b - rmse_a
    diffs = rmse_b - rmse_a
    d_bar = np.mean(diffs)
    s2 = np.var(diffs, ddof=1)
    
    # Nadeau-Bengio correction factor: (1 / J) + (n_test / n_train)
    # where J = total folds = k_repeats * n_splits = 100
    # correction = (1 / 100) + (6 / 24) = 0.01 + 0.25 = 0.26
    correction = (1.0 / (k_repeats * n_splits)) + (float(n_test) / float(n_train))
    sigma_nb = np.sqrt(correction * s2)
    
    if sigma_nb < 1e-12:
        return 0.0, 1.0
    t_stat = d_bar / sigma_nb
    df = k_repeats - 1 # 19 degrees of freedom
    p_val = 2.0 * (1.0 - student_t.cdf(np.abs(t_stat), df=df))
    return t_stat, p_val

outcomes = [
    ('vo2_max_change_verified', 'vo2_max_baseline', 'delta_vo2max'),
    ('pct_body_fat_change_verified', 'pct_body_fat_baseline', 'delta_pct_body_fat')
]

records = []

for target_col, baseline_col, outcome_name in outcomes:
    y = pheno[target_col].values
    X_m1 = get_base_X(target_col, baseline_col)
    
    # Baseline M1: Ridge alpha=1.0
    m1_repeats, m1_animal = run_model_cv(X_m1, y, lambda: Ridge(alpha=1.0))
    
    comparators = [
        ('Tuned_Ridge_alpha_0.1', lambda: Ridge(alpha=0.1), X_m1),
        ('Tuned_Ridge_alpha_0.5', lambda: Ridge(alpha=0.5), X_m1),
        ('OLS_LinearRegression', lambda: LinearRegression(), X_m1),
        ('Ablation_Group_Sex_Only', lambda: Ridge(alpha=1.0), X_m1[:, :3]),
    ]
    
    # Add SKMVL PCA model
    if 'SKMVL' in expr:
        # Precompute top 2 PCA on whole cohort for comparative model run
        pca = PCA(n_components=2, random_state=42)
        skmvl_pca = pca.fit_transform(expr['SKMVL'].values)
        X_m2b = np.hstack([X_m1, skmvl_pca])
        comparators.append(('M2b_SKMVL_PCA2', lambda: Ridge(alpha=10.0), X_m2b))
        
    for comp_name, comp_factory, comp_X in comparators:
        comp_repeats, comp_animal = run_model_cv(comp_X, y, comp_factory)
        
        # 1. Animal-level paired t-test (N=30, df=29)
        t_animal, p_animal = ttest_rel(comp_animal, m1_animal)
        
        # 2. Wilcoxon signed-rank test
        try:
            w_res = wilcoxon(comp_animal, m1_animal)
            w_stat, p_wilcoxon = w_res.statistic, w_res.pvalue
        except Exception:
            w_stat, p_wilcoxon = np.nan, np.nan
            
        # 3. Nadeau-Bengio corrected test (df=19)
        t_nb, p_nb = nadeau_bengio_test(m1_repeats, comp_repeats)
        
        records.append({
            'outcome': outcome_name,
            'comparator_model': comp_name,
            'reference_model': 'M1_Baseline_Ridge_1.0',
            'm1_mean_rmse': np.mean(m1_repeats),
            'comp_mean_rmse': np.mean(comp_repeats),
            'delta_rmse': np.mean(comp_repeats) - np.mean(m1_repeats),
            'm1_mean_mae': np.mean(m1_animal),
            'comp_mean_mae': np.mean(comp_animal),
            'delta_mae': np.mean(comp_animal) - np.mean(m1_animal),
            'animal_paired_t_stat': t_animal,
            'animal_paired_t_df': len(bids) - 1,
            'animal_paired_t_pvalue': p_animal,
            'wilcoxon_stat': w_stat,
            'wilcoxon_pvalue': p_wilcoxon,
            'nadeau_bengio_t_stat': t_nb,
            'nadeau_bengio_df': 19,
            'nadeau_bengio_pvalue': p_nb,
            'statistically_significant_p05': bool(p_animal < 0.05)
        })

df_tests = pd.DataFrame(records)
out_csv = os.path.join(OUTPUT_DIR, "model_comparison_tests.csv")
df_tests.to_csv(out_csv, index=False)
print(f"Model comparison tests complete. Saved to {out_csv}")
print(df_tests[['outcome', 'comparator_model', 'delta_rmse', 'animal_paired_t_pvalue', 'wilcoxon_pvalue', 'nadeau_bengio_pvalue']])
