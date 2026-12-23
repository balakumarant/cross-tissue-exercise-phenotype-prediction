
"""
Corrected Robustness and Sensitivity Analysis Pipeline

Corrections:
1. Correct lowercase sex encoding.
2. Preserve binary indicators as 0/1.
3. Standardize continuous variables within training folds only.
4. Preserve PCA sensitivity with appropriate feature scaling.
5. Avoid duplicate alpha configurations.
6. Write outputs to a separate directory.
7. Do not modify the locked primary model or original results.
"""

import os
import json
import warnings

import numpy as np
import pandas as pd

from sklearn.linear_model import Ridge, LinearRegression
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold, LeaveOneOut
from sklearn.metrics import (
    mean_squared_error,
    r2_score,
    mean_absolute_error
)

from scipy.stats import pearsonr


# ============================================================
# 1. CONFIGURATION
# ============================================================

OUTPUT_DIR = "stage8_full_model_completion/05_robustness_corrected"
os.makedirs(OUTPUT_DIR, exist_ok=True)

CANONICAL_SEEDS = [
    42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
    111, 222, 333, 444, 555, 666, 777, 888, 999, 1234
]

EXPECTED_ANIMALS = 30

warnings.filterwarnings("default")


# ============================================================
# 2. LOAD AND VALIDATE DATA
# ============================================================

ac = pd.read_csv("data/processed/analysis_cohort.csv")
pv = pd.read_csv("data/processed/phenotype_validated.csv")

ac["animal_bid"] = ac["animal_bid"].astype(str)
pv["animal_bid"] = pv["animal_bid"].astype(str)

eligible = ac[
    ac["eligible_30_animal_outcome_cohort"] == 1
].copy()

cols_to_add = [
    c for c in pv.columns
    if c not in eligible.columns or c == "animal_bid"
]

pheno = (
    eligible
    .merge(pv[cols_to_add], on="animal_bid")
    .reset_index(drop=True)
)

if len(pheno) != EXPECTED_ANIMALS:
    raise ValueError(
        f"Expected {EXPECTED_ANIMALS} eligible animals, "
        f"but found {len(pheno)}."
    )

if pheno["animal_bid"].duplicated().any():
    raise ValueError("Duplicate animal_bid values detected.")

pheno["sex"] = pheno["sex"].astype(str).str.strip().str.lower()
pheno["training_group"] = (
    pheno["training_group"].astype(str).str.strip()
)

if not set(pheno["sex"].unique()).issubset({"male", "female"}):
    raise ValueError(
        f"Unexpected sex labels: {pheno['sex'].unique().tolist()}"
    )

bids = pheno["animal_bid"].tolist()
n_animals = len(pheno)

strata = (
    pheno["training_group"].astype(str)
    + "_"
    + pheno["sex"].astype(str)
)

print(f"Validated cohort: {n_animals} animals")
print("Sex distribution:")
print(pheno["sex"].value_counts())
print("Training group distribution:")
print(pheno["training_group"].value_counts())


# ============================================================
# 3. LOAD TRANSCRIPTOMIC MATRICES
# ============================================================

tissues = ["SKMGN", "SKMVL", "WATSC", "BAT"]

expr = {}

for tissue in tissues:

    fpath = (
        f"data/processed/"
        f"{tissue}_normalized_expression.parquet"
    )

    if os.path.exists(fpath):

        df = pd.read_parquet(fpath)
        df.index = df.index.astype(str)

        missing = set(bids) - set(df.index)

        if missing:
            raise ValueError(
                f"{tissue}: missing {len(missing)} cohort animals."
            )

        expr[tissue] = df.loc[bids].copy()

        print(
            f"Loaded {tissue}: "
            f"{expr[tissue].shape[0]} animals, "
            f"{expr[tissue].shape[1]} features"
        )


# ============================================================
# 4. FEATURE EXTRACTION
# ============================================================

def get_features(df, target_col, baseline_col, config="M1"):

    X_dict = {}

    # Binary indicators: retain 0/1 encoding.
    X_dict["group_4w"] = (
        df["training_group"] == "4w"
    ).astype(float).values

    X_dict["group_8w"] = (
        df["training_group"] == "8w"
    ).astype(float).values

    X_dict["sex_male"] = (
        df["sex"] == "male"
    ).astype(float).values

    if config == "Group_Sex_Only":
        return pd.DataFrame(X_dict)

    # Continuous baseline outcome.
    X_dict["baseline_outcome"] = (
        df[baseline_col].astype(float).values
    )

    if config == "M1":
        return pd.DataFrame(X_dict)

    elif config == "M1_Weight":

        bw_col = [
            c for c in df.columns
            if "weight" in c.lower()
            and "baseline" in c.lower()
        ]

        if not bw_col:
            raise ValueError(
                "M1_Weight requested, but no baseline weight "
                "column was found."
            )

        X_dict["baseline_weight"] = (
            df[bw_col[0]].astype(float).values
        )

        return pd.DataFrame(X_dict)

    elif config == "M1_Interaction":

        X_dict["sex_x_4w"] = (
            X_dict["sex_male"] * X_dict["group_4w"]
        )

        X_dict["sex_x_8w"] = (
            X_dict["sex_male"] * X_dict["group_8w"]
        )

        return pd.DataFrame(X_dict)

    return pd.DataFrame(X_dict)


# ============================================================
# 5. SELECTIVE TRAINING-FOLD SCALING
# ============================================================

def scale_selected_columns(
    X_train,
    X_test,
    scale_columns
):
    """
    Standardize only specified continuous columns.

    All other columns retain their original values.
    The scaler is fitted exclusively on training data.
    """

    X_train_sc = X_train.copy().astype(float)
    X_test_sc = X_test.copy().astype(float)

    if not scale_columns:
        return X_train_sc, X_test_sc

    scaler = StandardScaler()

    X_train_sc[:, scale_columns] = scaler.fit_transform(
        X_train[:, scale_columns]
    )

    X_test_sc[:, scale_columns] = scaler.transform(
        X_test[:, scale_columns]
    )

    return X_train_sc, X_test_sc


# ============================================================
# 6. CROSS-VALIDATION EVALUATION
# ============================================================

def evaluate_cv(
    X,
    y,
    model,
    cv_splits,
    scale_columns=None,
    compute_correlation=True
):

    repeat_rmses = []
    repeat_r2s = []
    repeat_maes = []
    repeat_pearsons = []

    all_y_true = []
    all_y_pred = []

    if scale_columns is None:
        scale_columns = list(range(X.shape[1]))

    for split in cv_splits:

        split_y_true = []
        split_y_pred = []

        for train_idx, test_idx in split:

            X_train = X[train_idx]
            X_test = X[test_idx]

            y_train = y[train_idx]
            y_test = y[test_idx]

            X_train_sc, X_test_sc = scale_selected_columns(
                X_train,
                X_test,
                scale_columns
            )

            model.fit(X_train_sc, y_train)

            preds = model.predict(X_test_sc)

            split_y_true.extend(y_test)
            split_y_pred.extend(preds)

            all_y_true.extend(y_test)
            all_y_pred.extend(preds)

        r_rmse = np.sqrt(
            mean_squared_error(split_y_true, split_y_pred)
        )

        r_r2 = r2_score(split_y_true, split_y_pred)

        r_mae = mean_absolute_error(
            split_y_true, split_y_pred
        )

        repeat_rmses.append(r_rmse)
        repeat_r2s.append(r_r2)
        repeat_maes.append(r_mae)

        if (
            compute_correlation
            and np.std(split_y_pred) > 1e-8
        ):

            r_corr, _ = pearsonr(
                split_y_true, split_y_pred
            )

            repeat_pearsons.append(r_corr)

        else:
            repeat_pearsons.append(0.0)

    pooled_rmse = np.sqrt(
        mean_squared_error(all_y_true, all_y_pred)
    )

    pooled_r2 = r2_score(all_y_true, all_y_pred)

    pooled_mae = mean_absolute_error(
        all_y_true, all_y_pred
    )

    pooled_corr = (
        pearsonr(all_y_true, all_y_pred)[0]
        if np.std(all_y_pred) > 1e-8
        else 0.0
    )

    return {
        "repeat_mean_rmse": float(np.mean(repeat_rmses)),
        "repeat_sd_rmse": float(np.std(repeat_rmses)),
        "repeat_mean_r2": float(np.mean(repeat_r2s)),
        "repeat_sd_r2": float(np.std(repeat_r2s)),
        "repeat_mean_mae": float(np.mean(repeat_maes)),
        "repeat_sd_mae": float(np.std(repeat_maes)),
        "repeat_mean_r": float(np.mean(repeat_pearsons)),
        "repeat_sd_r": float(np.std(repeat_pearsons)),
        "pooled_rmse": float(pooled_rmse),
        "pooled_r2": float(pooled_r2),
        "pooled_mae": float(pooled_mae),
        "pooled_r": float(pooled_corr),
        "n_splits": len(cv_splits),
        "n_folds_total": sum(len(s) for s in cv_splits)
    }


# ============================================================
# 7. GENERATE CROSS-VALIDATION SPLITS
# ============================================================

print("\nGenerating canonical CV splits...")

splits_20x = []

for seed in CANONICAL_SEEDS:

    skf = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=seed
    )

    splits_20x.append(
        list(skf.split(pheno, strata))
    )

splits_10x = splits_20x[:10]
splits_5x = splits_20x[:5]

loo = LeaveOneOut()

splits_loocv = [
    list(loo.split(pheno))
]

targets = [
    (
        "vo2_max_change_verified",
        "vo2_max_baseline",
        "Delta_VO2max"
    ),
    (
        "pct_body_fat_change_verified",
        "pct_body_fat_baseline",
        "Delta_Pct_Body_Fat"
    )
]

results = []

print("\nRunning corrected robustness analysis...")


# ============================================================
# 8. MAIN ROBUSTNESS ANALYSIS
# ============================================================

for target_col, baseline_col, target_label in targets:

    print(f"\nProcessing target: {target_label}")

    y = pheno[target_col].astype(float).values

    # --------------------------------------------------------
    # 8A. REGULARIZATION SENSITIVITY
    # --------------------------------------------------------

    X_m1 = get_features(
        pheno,
        target_col,
        baseline_col,
        "M1"
    ).values

    # M1 columns:
    # 0 = group_4w
    # 1 = group_8w
    # 2 = sex_male
    # 3 = baseline_outcome
    M1_SCALE_COLUMNS = [3]

    alphas = [
        0.001, 0.01, 0.1, 0.5, 1.0,
        2.0, 5.0, 10.0, 20.0, 50.0, 100.0
    ]

    for alpha in alphas:

        res = evaluate_cv(
            X_m1,
            y,
            Ridge(alpha=alpha),
            splits_20x,
            scale_columns=M1_SCALE_COLUMNS
        )

        res.update({
            "target": target_label,
            "category": "regularization_sensitivity",
            "model_variant": f"Ridge_alpha_{alpha}",
            "alpha": alpha,
            "features": "M1",
            "cv_scheme": "20x5_CV"
        })

        results.append(res)

    # OLS sensitivity
    res_ols = evaluate_cv(
        X_m1,
        y,
        LinearRegression(),
        splits_20x,
        scale_columns=M1_SCALE_COLUMNS
    )

    res_ols.update({
        "target": target_label,
        "category": "regularization_sensitivity",
        "model_variant": "OLS_LinearRegression",
        "alpha": 0.0,
        "features": "M1",
        "cv_scheme": "20x5_CV"
    })

    results.append(res_ols)

    # --------------------------------------------------------
    # 8B. FEATURE ABLATION
    # --------------------------------------------------------

    feature_configs = [
        "Group_Sex_Only",
        "M1",
        "M1_Weight",
        "M1_Interaction"
    ]

    best_alpha = (
        1.0
        if target_label == "Delta_VO2max"
        else 0.5
    )

    for fc in feature_configs:

        X_fc = get_features(
            pheno,
            target_col,
            baseline_col,
            fc
        ).values

        if fc == "Group_Sex_Only":
            feature_scale_columns = []

        elif fc == "M1":
            feature_scale_columns = [3]

        elif fc == "M1_Weight":
            feature_scale_columns = [3, 4]

        elif fc == "M1_Interaction":
            feature_scale_columns = [3]

        else:
            raise ValueError(f"Unknown configuration: {fc}")

        # Unique alpha values; avoids duplicate VO2 alpha=1.
        feature_alphas = sorted(set([1.0, best_alpha]))

        for alpha in feature_alphas:

            if fc == "M1" and alpha == 1.0:
                continue

            res = evaluate_cv(
                X_fc,
                y,
                Ridge(alpha=alpha),
                splits_20x,
                scale_columns=feature_scale_columns
            )

            res.update({
                "target": target_label,
                "category": "feature_ablation",
                "model_variant": f"{fc}_alpha_{alpha}",
                "alpha": alpha,
                "features": fc,
                "cv_scheme": "20x5_CV"
            })

            results.append(res)

    # --------------------------------------------------------
    # 8C. CV SCHEME SENSITIVITY
    # --------------------------------------------------------

    cv_schemes = [
        ("20x5_CV", splits_20x),
        ("10x5_CV", splits_10x),
        ("5x5_CV", splits_5x),
        ("LOOCV_Sensitivity", splits_loocv)
    ]

    for cv_name, cv_split in cv_schemes:

        res = evaluate_cv(
            X_m1,
            y,
            Ridge(alpha=1.0),
            cv_split,
            scale_columns=M1_SCALE_COLUMNS
        )

        res.update({
            "target": target_label,
            "category": "cv_scheme_sensitivity",
            "model_variant": f"M1_alpha_1.0_{cv_name}",
            "alpha": 1.0,
            "features": "M1",
            "cv_scheme": cv_name
        })

        results.append(res)

    # --------------------------------------------------------
    # 8D. PCA COMPONENT COUNT SENSITIVITY
    # --------------------------------------------------------

    if "SKMGN" in expr:

        gene_data = expr["SKMGN"].values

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

                    X_tr_base = X_m1[train_idx]
                    X_te_base = X_m1[test_idx]

                    G_tr = gene_data[train_idx]
                    G_te = gene_data[test_idx]

                    y_tr = y[train_idx]
                    y_te = y[test_idx]

                    # Training-only gene filtering.
                    gene_iqrs = (
                        np.percentile(G_tr, 75, axis=0)
                        - np.percentile(G_tr, 25, axis=0)
                    )

                    top_idx = np.argsort(gene_iqrs)[-2000:]

                    G_tr_top = G_tr[:, top_idx]
                    G_te_top = G_te[:, top_idx]

                    # PCA fitted only on training data.
                    pca = PCA(
                        n_components=k,
                        random_state=42
                    )

                    G_tr_pca = pca.fit_transform(G_tr_top)
                    G_te_pca = pca.transform(G_te_top)

                    # Combine baseline and PCA features.
                    X_tr_comb = np.hstack([
                        X_tr_base,
                        G_tr_pca
                    ])

                    X_te_comb = np.hstack([
                        X_te_base,
                        G_te_pca
                    ])

                    # Preserve binary M1 indicators.
                    # Scale baseline and PCA components only.
                    pca_scale_columns = list(
                        range(3, X_tr_comb.shape[1])
                    )

                    X_tr_sc, X_te_sc = scale_selected_columns(
                        X_tr_comb,
                        X_te_comb,
                        pca_scale_columns
                    )

                    model = Ridge(alpha=10.0)

                    model.fit(X_tr_sc, y_tr)

                    preds = model.predict(X_te_sc)

                    split_y_true.extend(y_te)
                    split_y_pred.extend(preds)

                    all_y_true.extend(y_te)
                    all_y_pred.extend(preds)

                repeat_rmses.append(
                    np.sqrt(
                        mean_squared_error(
                            split_y_true,
                            split_y_pred
                        )
                    )
                )

                repeat_r2s.append(
                    r2_score(split_y_true, split_y_pred)
                )

                repeat_maes.append(
                    mean_absolute_error(
                        split_y_true, split_y_pred
                    )
                )

                if np.std(split_y_pred) > 1e-8:

                    r_corr, _ = pearsonr(
                        split_y_true,
                        split_y_pred
                    )

                    repeat_pearsons.append(r_corr)

                else:
                    repeat_pearsons.append(0.0)

            p_rmse = np.sqrt(
                mean_squared_error(all_y_true, all_y_pred)
            )

            p_r2 = r2_score(all_y_true, all_y_pred)

            p_mae = mean_absolute_error(
                all_y_true, all_y_pred
            )

            p_corr = (
                pearsonr(all_y_true, all_y_pred)[0]
                if np.std(all_y_pred) > 1e-8
                else 0.0
            )

            results.append({
                "target": target_label,
                "category": "pca_dimension_sensitivity",
                "model_variant": f"SKMGN_PCA_{k}_Ridge_10.0",
                "alpha": 10.0,
                "features": f"M1 + SKMGN_PCA_{k}",
                "cv_scheme": "20x5_CV",
                "repeat_mean_rmse": float(np.mean(repeat_rmses)),
                "repeat_sd_rmse": float(np.std(repeat_rmses)),
                "repeat_mean_r2": float(np.mean(repeat_r2s)),
                "repeat_sd_r2": float(np.std(repeat_r2s)),
                "repeat_mean_mae": float(np.mean(repeat_maes)),
                "repeat_sd_mae": float(np.std(repeat_maes)),
                "repeat_mean_r": float(np.mean(repeat_pearsons)),
                "repeat_sd_r": float(np.std(repeat_pearsons)),
                "pooled_rmse": float(p_rmse),
                "pooled_r2": float(p_r2),
                "pooled_mae": float(p_mae),
                "pooled_r": float(p_corr),
                "n_splits": len(splits_20x),
                "n_folds_total": 100
            })


# ============================================================
# 9. SAVE RESULTS
# ============================================================

df_res = pd.DataFrame(results)

out_csv = os.path.join(
    OUTPUT_DIR,
    "robustness_results_corrected.csv"
)

df_res.to_csv(out_csv, index=False)

summary = {
    "analysis": "Corrected robustness and sensitivity analysis",
    "animals": n_animals,
    "cv_repeats": len(CANONICAL_SEEDS),
    "folds_per_repeat": 5,
    "total_outer_folds_per_target": 100,
    "configurations_evaluated": len(df_res),
    "sex_encoding": "lowercase male/female",
    "m1_binary_indicators_scaled": False,
    "m1_baseline_scaled_within_training_fold": True,
    "pca_binary_indicators_scaled": False,
    "original_results_overwritten": False,
    "output_file": out_csv
}

summary_path = os.path.join(
    OUTPUT_DIR,
    "robustness_corrected_execution_summary.json"
)

with open(summary_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

print("\n" + "=" * 60)
print("CORRECTED ROBUSTNESS ANALYSIS COMPLETED")
print("=" * 60)

print(f"Animals: {n_animals}")
print(f"Configurations evaluated: {len(df_res)}")
print(f"Results: {out_csv}")
print(f"Execution summary: {summary_path}")

print("\nConfiguration counts:")
print(
    df_res.groupby(
        ["target", "category"]
    ).size()
)
