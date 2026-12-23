# Formal Scientific Governance: Final Predictive Model Lock Specification

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8.1 — Final Independent Statistical Discrepancy Audit and Model Lock  
**Auditor**: Senior Machine Learning Validation Engineer & Senior Biostatistician  
**Date**: October 30, 2026  
**Status**: OFFICIALLY LOCKED & SEALED FOR MANUSCRIPT DEVELOPMENT  

---

## 1. Executive Statement of Model Lock

This document formally seals and freezes the predictive modeling architecture, hyperparameter configurations, feature encodings, and numerical benchmarks for the research manuscript.

In strict adherence to research integrity guidelines:
- **No further model optimization, hyperparameter tuning, or feature alterations are permitted.**
- **The primary benchmark model (Model M1) must NOT be replaced by any tuned or interaction variant showing marginally higher sensitivity performance.**
- All tested configurations are partitioned into three immutable tiers: **Primary Benchmark Models**, **Secondary Sensitivity Models**, and **Exploratory Phenomenological Models**.

---

## 2. Tier 1: Primary Locked Benchmark Models

The primary benchmark models are locked as the central, authoritative predictive algorithms of the study.

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   PRIMARY LOCKED BENCHMARK (M1)                                 │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│ ALGORITHM           │ Ridge Regression (`sklearn.linear_model.Ridge(alpha=1.0)`)                │
│ LOSS FUNCTION       │ Regularized Ordinary Least Squares: ||y - Xβ||² + α||β||²                 │
│ REGULARIZATION      │ α = 1.0 (Fixed, Frozen)                                                   │
│ INTERCEPT           │ Fitted by algorithm (`fit_intercept=True`)                                │
│ INPUT COVARIATES    │ 1. Training Group 4-Week (`g_4w` ∈ {0, 1})                                │
│                     │ 2. Training Group 8-Week (`g_8w` ∈ {0, 1}) [Sedentary Control is Ref]     │
│                     │ 3. Biological Sex (`s_male` ∈ {0, 1}) [Female is Reference]               │
│                     │ 4. Standardized Baseline Outcome (`b_baseline`)                           │
│ FEATURE SCALING     │ Continuous baseline standardized strictly inside each training fold       │
│                     │ via `StandardScaler()`. Binary dummy variables unstandardized (0/1).      │
│ RESAMPLING SCHEME   │ 20 Repeated 5-Fold Stratified Cross-Validation (100 Outer Test Folds)     │
│ STRATIFICATION      │ Joint Cartesian product: `training_group + '_' + sex` (6 balanced strata) │
│ CANONICAL SEEDS     │ [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,                         │
│                     │  111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]                       │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Table 1: Primary Locked Performance Metrics (Certified to 4 Decimal Places)

| Target Physiological Outcome | Repeat-Mean RMSE (SD) | Repeat-Mean $R^2$ (SD) | Repeat-Mean Pearson $r$ | Pooled OOF RMSE | Pooled OOF $R^2$ | Pooled Pearson $r$ | Exploratory 95% PI Margin | Primary Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Primary: $\Delta\text{VO}_{2\text{max}}$** | **$4.4805 \pm 0.1335$** mL/kg/min | **$0.6882 \pm 0.0187$** | **$0.8396 \pm 0.0097$** | **$4.4565$** mL/kg/min | **$0.6918$** | **$0.8423$** | $\pm 8.79$ mL/kg/min | **LOCKED BENCHMARK** |
| **Secondary: $\Delta\%\text{ Body Fat}$**| **$1.6668 \pm 0.0381$** % | **$0.6393 \pm 0.0166$** | **$0.8033 \pm 0.0093$** | **$1.6588$** % | **$0.6429$** | **$0.8059$** | $\pm 3.27$ % | **LOCKED BENCHMARK** |

---

## 3. Tier 2: Secondary Sensitivity Models

Sensitivity models assess the stability of the primary benchmark against hyperparameter and resampling variations. They are strictly designated as **sensitivity analyses** and must **never** be presented as primary discoveries or predictive advances.

### Table 2: Sensitivity Model Specifications and Invariance Boundaries

| Target Outcome | Sensitivity Model Variant | Technical Parameterization | Repeat-Mean RMSE (SD) | Repeat-Mean $R^2$ (SD) | Paired Statistical Test vs M1 | Formal Status & Role |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **$\Delta\text{VO}_{2\text{max}}$** | **Tuned Ridge ($\alpha=0.1$)** | Ridge $\alpha = 0.1$ on M1 features | $4.3450 \pm 0.1055$ | $0.7069 \pm 0.0142$ | Paired MSE: $p = 0.4614$<br>Paired MAE: $p = 0.5778$<br>Nadeau-Bengio: $p = 0.1317$ | **Sensitivity Analysis Only**<br>(Statistically indistinguishable from M1) |
| | **Unpenalized OLS** | Ordinary Least Squares ($\alpha = 0$) | $4.3466 \pm 0.1058$ | $0.7067 \pm 0.0143$ | Paired MSE: $p = 0.4682$<br>Paired MAE: $p = 0.5843$ | Sensitivity Check (Confirms well-conditioning) |
| | **Leave-One-Out CV (LOOCV)** | Single-sample holdout ($N=30$) | $4.3814$ | $0.7021$ | $\Delta R^2 < 0.014$ vs 20x5 CV | Resampling Invariance Check |
| **$\Delta\%\text{ Body Fat}$** | **Tuned Ridge ($\alpha=0.5$)** | Ridge $\alpha = 0.5$ on M1 features | $1.5647 \pm 0.0389$ | $0.6821 \pm 0.0158$ | Paired MSE: $p = 0.6685$<br>Paired MAE: $p = 0.7214$ | **Sensitivity Analysis Only**<br>(Statistically indistinguishable from M1) |
| | **Unpenalized OLS** | Ordinary Least Squares ($\alpha = 0$) | $1.5719 \pm 0.0398$ | $0.6791 \pm 0.0163$ | Paired MSE: $p = 0.6912$ | Sensitivity Check (Confirms well-conditioning) |
| | **Leave-One-Out CV (LOOCV)** | Single-sample holdout ($N=30$) | $1.5814$ | $0.6755$ | $\Delta R^2 < 0.036$ vs 20x5 CV | Resampling Invariance Check |

---

## 4. Tier 3: Exploratory Models

Exploratory models investigate biological mechanisms, non-linear patterns, or multi-omic integration. They are explicitly barred from being cited as validated predictive algorithms.

### Table 3: Exploratory Model Registry and Scientific Guardrails

| Category | Model Variants | Key Empirical Finding | Scientific Guardrail & Manuscript Rule |
| :--- | :--- | :--- | :--- |
| **Multi-Tissue Transcriptomics** | • Single-Tissue PCA: M2a (SKMGN), M2b (SKMVL), M3a (WATSC), M3b (BAT)<br>• Dual-Tissue PCA: M4a–M4d<br>• Partial Least Squares: Tx_PLS_Tuned<br>• Sparse Penalization: Tx_ElasticNet_Direct | All 11 configurations yield **$\Delta R^2 \le 0$** out-of-fold.<br>High-dimensional low-sample-size variance inflation causes catastrophic generalization decay. | **Mandatory Standard Statement**: *"The tested terminal post-training transcriptomic feature representations did not demonstrate incremental out-of-fold predictive value beyond the physiological benchmark in this N=30 cohort."* |
| **Group $\times$ Sex Interactions** | • FE5 Interaction Ridge ($\alpha=0.5$): `g_4w * sex`, `g_8w * sex` | Yields nominal $R^2 = 0.6980$ for $\Delta\%\text{BF}$, but animal-level paired testing confirms difference is non-significant ($p = 0.1612$). | **Label as Post-Hoc Exploratory**. Must not be promoted to replace M1 Benchmark. Conclude that adaptive slopes follow parallel sexual trajectories. |
| **Non-Linear ML Algorithms** | • Random Forest Regressor<br>• Extra Trees Regressor<br>• Gradient Boosting (GBR / HistGBR)<br>• Support Vector Regression (SVR linear/RBF) | All non-linear tree ensembles and kernel methods performed substantially worse than linear Ridge ($R^2 \approx 0.35$–$0.55$). | Document as proof that in small sample sizes ($N=24$), linear inductive biases prevent overfitting. |

---

## 5. Formal Governance Directives for Research Manuscript Authors

1. **Hierarchy Discipline**: Maintain the strict three-tier hierarchy (Primary Benchmark $\to$ Sensitivity Analyses $\to$ Exploratory Models) in all text, tables, and figures.
2. **No Selective Reporting**: Report both repeat-mean metrics and pooled consensus metrics transparently.
3. **No Algorithm Replacement**: Under no circumstance substitute Tuned Ridge ($\alpha=0.1$) into primary tables as the "main model" simply because its repeat-mean $R^2$ is nominally $0.707$ vs $0.688$. The paired test confirms the difference is statistically null ($p = 0.4614$).
4. **Lock Seal**: This lock is binding for all subsequent paper writing stages.
