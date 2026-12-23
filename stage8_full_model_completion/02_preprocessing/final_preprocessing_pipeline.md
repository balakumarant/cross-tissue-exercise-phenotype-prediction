# Stage 8 Final Preprocessing Pipeline Specification

**Document Title**: Comprehensive Leakage-Free Preprocessing Architecture  
**Role**: Senior Machine Learning Research Scientist & Computational Biologist  
**Date**: October 30, 2026  
**Artifact Directory**: `stage8_full_model_completion/02_preprocessing/`  

---

## 1. Pipeline Overview & Design Principles

The data preprocessing and feature engineering pipeline for the MoTrPAC rat endurance-training cohort was established to ensure complete reproducibility, numerical stability, and total isolation between training and testing partitions.

```
+----------------------------------------------------------------------------------------------------+
|                                    RAW DATA VALIDATION & EXTRACTION                                |
| - Phenotypes: PHENO.parquet (N=147 registered animals)                                             |
| - RNA-Seq Metadata: TRNSCRPT_META.parquet (899 biospecimens across 19 tissues)                     |
| - Filter to outcome-complete cohort: N=30 animals (10 Control, 10 4-week, 10 8-week; 15F/15M)      |
+----------------------------------------------------------------------------------------------------+
                                                  |
                                                  v
+----------------------------------------------------------------------------------------------------+
|                                     OUTCOME & COVARIATE AUDIT                                      |
| - Primary Target: Delta VO2max = VO2max_post - VO2max_baseline (mL/kg/min)                         |
| - Secondary Target: Delta % Body Fat = Fat_post - Fat_baseline (percentage points)                 |
| - Prespecified Covariates: Training Group (0/4/8w), Biological Sex (F/M), Baseline Value           |
| - Disallowed Predictors: Any post-intervention physiological measurement or derived target         |
+----------------------------------------------------------------------------------------------------+
                                                  |
                                                  v
+----------------------------------------------------------------------------------------------------+
|                                  STRATIFIED CROSS-VALIDATION SPLIT                                 |
| - 20 repeated runs of 5-fold cross-validation (100 total outer test folds)                         |
| - Stratification on (Training Group x Sex) guaranteeing exactly 1 animal per stratum in test fold  |
| - Animal-level isolation: N_train = 24 animals (80%), N_test = 6 animals (20%)                      |
+----------------------------------------------------------------------------------------------------+
                                                  |
                                                  v
+----------------------------------------------------------------------------------------------------+
|                              TRAINING-ONLY PREPROCESSING & FEATURE EXTRACTION                      |
| (Executed strictly on N_train = 24; zero test-set information utilized)                           |
| 1. Continuous Phenotypic Scaling: StandardScaler().fit(X_train)                                    |
| 2. Transcriptomic Gene Filtering: Low-expression filtered (>= 1.0 CPM in >= 10 samples)            |
| 3. Highly Variable Gene Selection: Top 500 genes by IQR across training samples only               |
| 4. Dimensionality Reduction: PCA(n_components=2..5).fit(X_train_filtered)                         |
| 5. Inner Hyperparameter Tuning: 3-fold inner CV strictly within training fold for alpha / l1_ratio |
+----------------------------------------------------------------------------------------------------+
                                                  |
                                                  v
+----------------------------------------------------------------------------------------------------+
|                                 TEST PARTITION PROJECTION & EVALUATION                             |
| - Continuous Phenotypes: X_test_scaled = Scaler_train.transform(X_test)                            |
| - Expression Features: X_test_pca = PCA_train.transform(X_test_filtered)                           |
| - Out-of-fold Prediction: y_pred = Model_train.predict(X_test)                                     |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. Step-by-Step Mathematical Operations

### Step 1: Cohort Validation & Sample Alignment
- The 30 outcome-complete animals are identified by `eligible_30_animal_outcome_cohort == 1` in `data/processed/analysis_cohort.csv`.
- Each animal is matched across 4 tissue biospecimen vial labels (`SKMGN`, `SKMVL`, `WATSC`, `BAT`) from `data/processed/sample_mapping_validated.csv`.

### Step 2: Phenotypic Feature Preparation
- **Training Group**: Coded as two binary indicator dummy variables ($X_{4w}, X_{8w}$), with Sedentary Control as the reference category ($0, 0$).
- **Biological Sex**: Coded as a single binary indicator variable ($X_{\text{male}} = 1$ for Male, $0$ for Female).
- **Baseline Covariates**: $\text{VO}_{2\text{max, baseline}}$ or $\%\text{ Body Fat}_{\text{baseline}}$.
- **Standardization**: Within each fold:
  $$\mu_{\text{train}} = \frac{1}{n_{\text{train}}} \sum_{i=1}^{n_{\text{train}}} x_i, \quad \sigma_{\text{train}} = \sqrt{\frac{1}{n_{\text{train}}-1} \sum_{i=1}^{n_{\text{train}}} (x_i - \mu_{\text{train}})^2}$$
  $$\tilde{x}_{\text{train}, i} = \frac{x_i - \mu_{\text{train}}}{\sigma_{\text{train}}}, \quad \tilde{x}_{\text{test}, j} = \frac{x_j - \mu_{\text{train}}}{\sigma_{\text{train}}}$$

### Step 3: Expression Matrix Preprocessing
- Expression matrices are stored in $\log_2(\text{CPM} + 0.5)$ normalized via Trimmed Mean of M-values (TMM).
- Within training fold $k$:
  1. Standardize each gene column to zero mean and unit variance across training animals.
  2. Compute interquartile range (IQR) for gene $g$:
     $$\text{IQR}_g = Q_{0.75}(e_{g, \text{train}}) - Q_{0.25}(e_{g, \text{train}})$$
  3. Rank genes by $\text{IQR}_g$ and retain the top $500$ genes.
  4. Fit Principal Component Analysis on the $24 \times 500$ matrix:
     $$\mathbf{E}_{\text{train}} = \mathbf{U} \mathbf{\Sigma} \mathbf{V}^T$$
  5. The rotation matrix $\mathbf{V}_{k}$ is applied to project test animals:
     $$\mathbf{Z}_{\text{test}} = \mathbf{E}_{\text{test}} \mathbf{V}_{k}$$

---

## 3. Strict Preprocessing Boundaries & Guarantees

1. **No Target Leakage**: Target outcomes ($\Delta\text{VO}_{2\text{max}}$, $\Delta\%\text{ Body Fat}$) and post-intervention measurements ($\text{VO}_{2\text{max, post}}$, $\%\text{ Body Fat}_{\text{post}}$) are strictly isolated and never enter predictor feature matrices.
2. **No Scaling Leakage**: Global standardization across all 30 animals is prohibited. All scalers are fit exclusively on training instances ($N = 24$).
3. **No Feature Selection Leakage**: IQR gene filtering and PCA rotations are derived exclusively from training fold animals.
4. **No Hyperparameter Leakage**: Regularization strength ($\alpha$) and ElasticNet mixing parameters ($\ell_1$) are selected via an inner 3-fold cross-validation loop on the training fold only.
