# Stage 7.2 Independent Cross-Validation & Data Leakage Audit

## 1. Cross-Validation Architecture Verification

The cross-validation pipeline implemented in `scripts/stage7_1_experiment.py` and saved in `stage7_1_model_optimisation/oof_predictions.csv` was audited across all execution lines and output arrays.

### Verification Checklist
| Audit Criterion | Protocol Specification | Actual Implementation | Audit Status | Evidence / Code Verification |
| :--- | :---: | :---: | :---: | :--- |
| **Number of Repeats** | 20 independent seeds | 20 independent seeds | **VERIFIED** | Seeds: 42, 123, 456, 789, 404, 505, 606, 707, 808, 909, 111, 222, 333, 444, 555, 666, 777, 888, 999, 1234. |
| **Number of Outer Folds** | 5 folds per repeat | 5 folds per repeat | **VERIFIED** | Total outer test partitions: $20 \times 5 = 100$ test folds. |
| **Cohort Size per Fold** | $N = 30$ ($24$ train, $6$ test) | $24$ train, $6$ test | **VERIFIED** | Each test fold contains exactly $6$ animals ($20\%$ test split). |
| **Stratification Scheme** | Group $\times$ Sex ($6$ strata) | Group $\times$ Sex ($6$ strata) | **VERIFIED** | `StratifiedKFold(n_splits=5)` on `training_group + '_' + sex`. Exactly 1 rat from each of the 6 strata per test fold. |
| **Outer Split Alignment** | Identical outer splits across all 31 models | Identical outer splits across all 31 models | **VERIFIED** | The exact same index arrays (`tr_idx`, `te_idx`) were passed to all model architectures within each fold. |
| **Inner CV Isolation** | Inner loop restricted to training fold | Inner 3-fold CV on `tr_idx` only | **VERIFIED** | `inner_cv.split(X_tr, strata.iloc[tr_idx])`. Test fold `te_idx` was never touched during parameter tuning. |
| **Continuous Scaling** | Fit strictly on training fold | `StandardScaler().fit(X[tr_idx])` | **VERIFIED** | Scalers were instantiated and fit solely on `tr_idx`; test fold `te_idx` was transformed using training mean and variance. |
| **Gene IQR Selection** | Top 500 variable genes from training fold | IQR calculated strictly on `e_tr_sc` | **VERIFIED** | Interquartile range computed on `e_raw[tr_idx]`; test set gene rankings never influenced feature subsetting. |
| **PCA Decompositions** | PCA fit strictly on training fold | `pca.fit_transform(e_tr_sc[:, top_idx])` | **VERIFIED** | Principal components fit on training fold; test fold projected via `pca.transform()`. |
| **No Outcome Leakage** | Test outcomes isolated | `y_te` evaluated post-hoc | **VERIFIED** | Predictions generated via `reg.predict(X_te)` and evaluated against `y_te` without feedback. |

---

## 2. Distinction Between Evaluation Levels

In small-sample biostatistics ($N = 30$), cross-validation results can be summarized at three distinct mathematical levels. Conflating these levels produces confusion regarding degrees of freedom and sampling uncertainty.

```
+--------------------------------------------------------------------------------------------------+
| LEVEL 1: FOLD-LEVEL METRICS (K = 100 test folds)                                                |
| - Evaluates individual 6-animal test partitions: RMSE_k = sqrt(1/6 sum (y_i - y_hat_i)^2)       |
| - High variance due to small n_test = 6 (individual animals heavily swing single-fold RMSE).     |
| - CRITICAL: Folds are NOT independent (animals appear in 20 different training/test splits).     |
+--------------------------------------------------------------------------------------------------+
                                               |
                                               v
+--------------------------------------------------------------------------------------------------+
| LEVEL 2: REPEAT-LEVEL METRICS (R = 20 repeated CV runs)                                         |
| - Full 30-animal out-of-fold predictions aggregated per random split seed.                      |
| - Yields a distribution of 20 complete-cohort RMSE, MAE, and R^2 estimates.                     |
| - Summarized as Mean +/- SD across the 20 repeats (e.g. M1 RMSE = 4.480 +/- 0.130 mL/kg/min).   |
| - Measures split-to-split partitioning stability.                                                |
+--------------------------------------------------------------------------------------------------+
                                               |
                                               v
+--------------------------------------------------------------------------------------------------+
| LEVEL 3: POOLED OOF / ENSEMBLE METRICS (N = 30 unique animals)                                  |
| - For each unique animal i in 1..30, compute its mean prediction across all 20 repeats:         |
|     y_hat_i_pooled = 1/20 sum_{r=1}^20 y_hat_i^(r)                                               |
| - Compute cohort RMSE, R^2, and calibration slope from these 30 consensus predictions.          |
| - Slightly reduces prediction variance via sub-sampling aggregation (M1 RMSE = 4.457 mL/kg/min).|
+--------------------------------------------------------------------------------------------------+
```

### Mathematical Formulation
1. **Fold-Level RMSE**:
   $$\text{RMSE}_{r, k} = \sqrt{\frac{1}{n_{\text{test}}} \sum_{i \in \mathcal{T}_{r,k}} (y_i - \hat{y}_{i}^{(r)})^2}, \quad n_{\text{test}} = 6$$
2. **Repeat-Level RMSE**:
   $$\text{RMSE}_r = \sqrt{\frac{1}{N} \sum_{i=1}^N (y_i - \hat{y}_{i}^{(r)})^2}, \quad N = 30$$
   $$\overline{\text{RMSE}} = \frac{1}{R} \sum_{r=1}^R \text{RMSE}_r, \quad \text{SD}_{\text{RMSE}} = \sqrt{\frac{1}{R-1} \sum_{r=1}^R (\text{RMSE}_r - \overline{\text{RMSE}})^2}, \quad R = 20$$
3. **Pooled Out-of-Fold RMSE**:
   $$\bar{y}_{i} = \frac{1}{R} \sum_{r=1}^R \hat{y}_{i}^{(r)}, \quad \text{RMSE}_{\text{pooled}} = \sqrt{\frac{1}{N} \sum_{i=1}^N (y_i - \bar{y}_i)^2}$$

---

## 3. Audit Finding on Independence of Folds

Treating the 100 test folds as independent observations when performing statistical tests (e.g., conducting a two-sample t-test with $N = 100$ or degrees of freedom $\text{df} = 99$) is **methodologically invalid**. 

Because each of the 30 animals is sampled exactly 20 times across the 100 folds, the test-fold prediction errors share strong positive covariance. Any naive statistical test that ignores this clustering severely underestimates the standard error of the difference and inflates Type I error rates.

Therefore, Stage 7.2 restricts inferential testing to:
1. **Animal-level paired differences** on the 30 consensus predictions ($\text{df} = 29$).
2. **Nadeau-Bengio corrected repeated cross-validation t-tests**, which explicitly scale the variance by:
   $$\text{Var}_{\text{corrected}} = \left( \frac{1}{R \cdot K} + \frac{n_{\text{test}}}{n_{\text{train}}} \right) S^2 = \left( \frac{1}{100} + \frac{6}{24} \right) S^2 = 0.26 \cdot S^2$$
