# Stage 3 Modeling Report: Multi-Tissue Transcriptomic Associations with Exercise Adaptation

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Auditor & Lead Modeler:** Computational Biologist, Biostatistician, and Machine-Learning Researcher  
**Status:** COMPLETED / EMPIRICAL EVALUATION VERIFIED  

---

## 1. Executive Summary

This report documents the statistical and machine-learning modeling framework implemented in Stage 3 to evaluate whether post-training skeletal muscle and adipose tissue transcriptomics provide incremental associative value beyond standard study-design and phenotypic covariates in the MoTrPAC adult rat endurance-training cohort.

### Key Empirical Findings:
1. **The Baseline Covariate Model (M1) Explains Substantial Variation:**
   - For the primary outcome ($\Delta \text{VO}_{2\text{max}}$), Model M1 (training group, biological sex, and baseline VO₂max) achieved an out-of-fold $R^2$ of **$0.688 \pm 0.018$** and an out-of-fold RMSE of **$4.480 \pm 0.130 \, mL \cdot kg^{-1} \cdot min^{-1}$** across 20 repeats of stratified 5-fold cross-validation.
   - For the secondary outcome ($\Delta \text{\% Body Fat}$), Model M1 achieved an out-of-fold $R^2$ of **$0.639 \pm 0.016$** and an out-of-fold RMSE of **$1.667 \pm 0.037$** percentage points.
2. **Transcriptomic Models Do Not Improve Out-of-Fold Generalization:**
   - Incorporating low-dimensional transcriptomic representations from skeletal muscle (Gastrocnemius `SKMGN`, Vastus Lateralis `SKMVL`) or adipose depots (Subcutaneous White Adipose `WATSC`, Brown Adipose `BAT`), either singly (M2, M3) or in paired combinations (M4), **systematically degraded out-of-fold performance**.
   - For $\Delta \text{VO}_{2\text{max}}$, single-tissue models yielded higher prediction errors:
     - M2a (`SKMGN`): RMSE = $6.903 \pm 0.235$ ($R^2 = 0.260$)
     - M2b (`SKMVL`): RMSE = $6.125 \pm 0.211$ ($R^2 = 0.417$)
     - M3a (`WATSC`): RMSE = $6.629 \pm 0.208$ ($R^2 = 0.318$)
     - M3b (`BAT`): RMSE = $7.980 \pm 0.308$ ($R^2 = 0.010$)
   - Paired-tissue models (M4) further increased generalization error:
     - M4a (`SKMGN` + `WATSC`): RMSE = $7.460 \pm 0.324$ ($R^2 = 0.135$)
     - M4c (`SKMGN` + `BAT`): RMSE = $8.534 \pm 0.506$ ($R^2 = -0.134$, worse than the mean baseline)
3. **Paired Statistical Significance:**
   - Paired Wilcoxon signed-rank tests across all evaluation repeats demonstrated that the increase in prediction error ($\Delta \text{RMSE} > 0$) for every transcriptome-augmented model relative to M1 is statistically significant ($p < 10^{-5}$).
4. **Methodological Takeaway:**
   - In a sample of $N=30$, physiological adaptation is overwhelmingly dominated by the experimental training dose and sex differences. Attempting to extract individualized multi-tissue transcriptomic predictor components introduces estimation variance and overfitting that cannot overcome the heavy sample-size constraint.

---

## 2. Analysis Cohort & Outcome Specifications

### Cohort Definition ($N=30$)
The primary analysis cohort is fixed at $N=30$ adult Sprague-Dawley rats with complete baseline and follow-up physiological testing:
- **Sedentary Controls ($N=10$):** 5 females, 5 males (sacrificed at Week 8; cage control).
- **4-Week Trained ($N=10$):** 5 females, 5 males (sacrificed at Week 4 post-training).
- **8-Week Trained ($N=10$):** 5 females, 5 males (sacrificed at Week 8 post-training).
- *(Note: 20 animals in the 1-week and 2-week cohorts were sacrificed at days 7 and 14 before follow-up exercise tests occurred, and are strictly excluded).*

### Outcomes
1. **Primary Outcome ($\Delta \text{VO}_{2\text{max}}$):**
   $$\Delta \text{VO}_{2\text{max}} = \text{vo2\_max\_2} - \text{vo2\_max\_1} \quad (mL \cdot kg^{-1} \cdot min^{-1})$$
   - Mean across cohort: $+2.75 \pm 8.17 \, mL \cdot kg^{-1} \cdot min^{-1}$ (Range: $-15.46$ to $+18.35$).
2. **Secondary Outcome ($\Delta \text{\% Body Fat}$):**
   $$\Delta \text{\% Body Fat} = \text{nmr\_fat\_2} - \text{nmr\_fat\_1} \quad (\text{percentage points})$$
   - Mean across cohort: $-0.53 \pm 2.82\%$ (Range: $-5.80\%$ to $+4.50\%$).
3. **Exploratory Outcome ($\Delta \text{\% Lean Mass}$):**
   $$\Delta \text{\% Lean Mass} = \text{nmr\_lean\_2} - \text{nmr\_lean\_1} \quad (\text{percentage points})$$
   - Mean across cohort: $+0.69 \pm 2.98\%$ (Range: $-5.20\%$ to $+6.90\%$).

---

## 3. Mathematical Formulation of Evaluated Models

All models were evaluated using the identical cross-validation splits and input data:

### Benchmark Models:
- **Null Model:**
  $$\hat{y}_{i} = \bar{y}_{\text{train}}$$
- **Model 1 (M1 — Baseline Covariates):**
  $$\hat{y}_{i} = \beta_0 + \beta_1 \mathbb{I}(\text{Group}_{i} = 4\text{w}) + \beta_2 \mathbb{I}(\text{Group}_{i} = 8\text{w}) + \beta_3 \mathbb{I}(\text{Sex}_{i} = \text{Male}) + \beta_4 z(\text{BaselineVal}_{i})$$
  Fit using Ridge regression ($\alpha = 1.0$) with internal standardization of continuous baseline values.
- **Model 1 Sensitivity (M1_nobaseline — Mathematical Coupling Check):**
  $$\hat{y}_{i} = \beta_0 + \beta_1 \mathbb{I}(\text{Group}_{i} = 4\text{w}) + \beta_2 \mathbb{I}(\text{Group}_{i} = 8\text{w}) + \beta_3 \mathbb{I}(\text{Sex}_{i} = \text{Male})$$
  Omits baseline outcome to rule out artifacts caused by baseline regression-to-the-mean coupling.

### Transcriptome-Augmented Models:
To prevent severe $P \gg N$ overfitting, transcriptomes ($13,774$ to $16,764$ genes) were projected into orthogonal Principal Components (PCs) fitted strictly on each training fold:
- **Model 2a (M2a_SKMGN — Gastrocnemius Muscle):**
  $$\hat{y}_{i} = \text{M1}_{i} + \gamma_{1} \text{PC}_{1}^{\text{SKMGN}} + \gamma_{2} \text{PC}_{2}^{\text{SKMGN}}$$
- **Model 2b (M2b_SKMVL — Vastus Lateralis Muscle):**
  $$\hat{y}_{i} = \text{M1}_{i} + \gamma_{1} \text{PC}_{1}^{\text{SKMVL}} + \gamma_{2} \text{PC}_{2}^{\text{SKMVL}}$$
- **Model 3a (M3a_WATSC — Subcutaneous White Adipose):**
  $$\hat{y}_{i} = \text{M1}_{i} + \delta_{1} \text{PC}_{1}^{\text{WATSC}} + \delta_{2} \text{PC}_{2}^{\text{WATSC}}$$
- **Model 3b (M3b_BAT — Brown Adipose):**
  $$\hat{y}_{i} = \text{M1}_{i} + \delta_{1} \text{PC}_{1}^{\text{BAT}} + \delta_{2} \text{PC}_{2}^{\text{BAT}}$$
- **Model 4 (M4 — Paired Muscle + Adipose):**
  - **M4a_SKMGN_WATSC:** $\text{M1} + \text{PC}_{1,2}^{\text{SKMGN}} + \text{PC}_{1,2}^{\text{WATSC}}$
  - **M4b_SKMVL_WATSC:** $\text{M1} + \text{PC}_{1,2}^{\text{SKMVL}} + \text{PC}_{1,2}^{\text{WATSC}}$
  - **M4c_SKMGN_BAT:** $\text{M1} + \text{PC}_{1,2}^{\text{SKMGN}} + \text{PC}_{1,2}^{\text{BAT}}$
  - **M4d_SKMVL_BAT:** $\text{M1} + \text{PC}_{1,2}^{\text{SKMVL}} + \text{PC}_{1,2}^{\text{BAT}}$

---

## 4. Cross-Validation & Data Leakage Prevention Protocol

1. **Repeated Stratified 5-Fold Cross-Validation:**
   - 20 independent random seeds $\rightarrow$ 100 evaluation splits.
   - Stratified by $\text{Group} \times \text{Sex}$ (6 strata, 5 animals per stratum).
   - In every fold:
     - Exactly 24 animals in the training fold ($n=4$ per stratum).
     - Exactly 6 animals in the test fold ($n=1$ per stratum: 1 control female, 1 control male, 1 4w female, 1 4w male, 1 8w female, 1 8w male).
2. **Absolute Data Leakage Guardrails:**
   - Feature standardization (Z-score scaling) was fit strictly on the 24 training animals and transformed onto the 6 test animals.
   - PCA dimensionality reduction was fit strictly on the 24 training expression profiles and projected onto test animals.
   - Zero test-fold data was observed during feature transformation or model fitting.

---

## 5. Comprehensive Performance Summary

### Primary Outcome: $\Delta \text{VO}_{2\text{max}}$ ($mL \cdot kg^{-1} \cdot min^{-1}$)

| Model Name | Predictors Included | Mean Test RMSE $\pm$ SD | Mean Test $R^2 \pm$ SD | Mean Pearson $r$ | Status Relative to M1 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Null** | Training fold mean | $8.122 \pm 0.059$ | $-0.024 \pm 0.015$ | $-0.193$ | Baseline Reference |
| **M1** | Group + Sex + Baseline VO₂max | **$4.480 \pm 0.130$** | **$0.688 \pm 0.018$** | **$0.840$** | **Best Performing Model** |
| **M1_nobaseline** | Group + Sex | $5.564 \pm 0.076$ | $0.519 \pm 0.013$ | $0.726$ | Substantial Signal Maintained |
| **M2a_SKMGN** | M1 + Gastrocnemius (2 PCs) | $6.903 \pm 0.235$ | $0.260 \pm 0.051$ | $0.520$ | Inferior ($p < 10^{-5}$) |
| **M2b_SKMVL** | M1 + Vastus Lateralis (2 PCs) | $6.125 \pm 0.211$ | $0.417 \pm 0.040$ | $0.667$ | Inferior ($p < 10^{-5}$) |
| **M3a_WATSC** | M1 + White Adipose (2 PCs) | $6.629 \pm 0.208$ | $0.318 \pm 0.044$ | $0.616$ | Inferior ($p < 10^{-5}$) |
| **M3b_BAT** | M1 + Brown Adipose (2 PCs) | $7.980 \pm 0.308$ | $0.010 \pm 0.076$ | $0.207$ | Near Null ($p < 10^{-5}$) |
| **M4a_SKMGN_WATSC** | M1 + SKMGN + WATSC | $7.460 \pm 0.324$ | $0.135 \pm 0.076$ | $0.376$ | Inferior ($p < 10^{-5}$) |
| **M4b_SKMVL_WATSC** | M1 + SKMVL + WATSC | $6.681 \pm 0.274$ | $0.306 \pm 0.057$ | $0.558$ | Inferior ($p < 10^{-5}$) |
| **M4c_SKMGN_BAT** | M1 + SKMGN + BAT | $8.534 \pm 0.506$ | $-0.134 \pm 0.134$ | $0.072$ | Worse than Null |
| **M4d_SKMVL_BAT** | M1 + SKMVL + BAT | $7.965 \pm 0.299$ | $0.014 \pm 0.074$ | $0.257$ | Near Null |

### Secondary Outcome: $\Delta \text{\% Body Fat}$ (percentage points)

| Model Name | Predictors Included | Mean Test RMSE $\pm$ SD | Mean Test $R^2 \pm$ SD | Mean Pearson $r$ | Status Relative to M1 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Null** | Training fold mean | $2.800 \pm 0.019$ | $-0.017 \pm 0.014$ | $-0.163$ | Baseline Reference |
| **M1** | Group + Sex + Baseline Fat % | **$1.667 \pm 0.037$** | **$0.639 \pm 0.016$** | **$0.803$** | **Best Performing Model** |
| **M1_nobaseline** | Group + Sex | $1.985 \pm 0.024$ | $0.489 \pm 0.013$ | $0.705$ | Substantial Signal Maintained |
| **M2a_SKMGN** | M1 + Gastrocnemius (2 PCs) | $1.972 \pm 0.059$ | $0.495 \pm 0.031$ | $0.719$ | Inferior ($p < 10^{-5}$) |
| **M2b_SKMVL** | M1 + Vastus Lateralis (2 PCs) | $2.103 \pm 0.038$ | $0.426 \pm 0.021$ | $0.689$ | Inferior ($p < 10^{-5}$) |
| **M3a_WATSC** | M1 + White Adipose (2 PCs) | $2.123 \pm 0.049$ | $0.415 \pm 0.027$ | $0.656$ | Inferior ($p < 10^{-5}$) |
| **M3b_BAT** | M1 + Brown Adipose (2 PCs) | $2.744 \pm 0.122$ | $0.021 \pm 0.086$ | $0.298$ | Near Null ($p < 10^{-5}$) |
| **M4a_SKMGN_WATSC** | M1 + SKMGN + WATSC | $2.064 \pm 0.084$ | $0.446 \pm 0.046$ | $0.672$ | Inferior ($p < 10^{-5}$) |
| **M4b_SKMVL_WATSC** | M1 + SKMVL + WATSC | $2.089 \pm 0.058$ | $0.433 \pm 0.031$ | $0.661$ | Inferior ($p < 10^{-5}$) |
| **M4c_SKMGN_BAT** | M1 + SKMGN + BAT | $2.355 \pm 0.111$ | $0.279 \pm 0.068$ | $0.536$ | Inferior ($p < 10^{-5}$) |
| **M4d_SKMVL_BAT** | M1 + SKMVL + BAT | $2.747 \pm 0.132$ | $0.018 \pm 0.094$ | $0.306$ | Near Null |
