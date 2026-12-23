# Stage 7.1 Data Audit and Provenance Reconciliation Report

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Document:** Step 1 Data Audit and Cross-Validation Reconciliations  
**Date:** October 2026 (Stage 7.1 Optimization)  
**Directory:** `stage7_1_model_optimisation/`

---

## 1. Executive Summary

This document performs the pre-optimization audit of the MoTrPAC rat endurance-training cohort, confirming animal identities, outcome completeness, multi-tissue profiling, and resolving the methodological discrepancy between the reported "20 repeated CV runs" and "25 outer folds".

---

## 2. Cohort Verification & Complete-Case Manifest

### 2.1 The Eligible $N = 30$ Outcome Cohort
Out of the $N = 147$ animals registered in the MoTrPAC adult 6-month endurance training study, $N = 50$ animals (25 females, 25 males) were selected for multi-tissue RNA sequencing across 5 intervention durations (Control, 1-Week, 2-Week, 4-Week, 8-Week).

The 1-week and 2-week training cohorts ($N = 20$ total; 10 in 1w, 10 in 2w; 5F/5M each) were sacrificed at days 7 and 14 for intermediate kinetic timepoints and did not undergo post-training physiological testing batteries. 

The validated physiological outcome modeling cohort contains exactly **$N = 30$ animals**:
- **Sedentary Control ($N = 10$):** 5 females, 5 males
- **4-Week Trained ($N = 10$):** 5 females, 5 males
- **8-Week Trained ($N = 10$):** 5 females, 5 males

### 2.2 Animal Identifiers (`animal_bid`)
All 30 animals have verified unique identifiers (`BID`s):
```text
Control: 90217, 90218, 90222, 90223, 90225, 90227, 90229, 90232, 90237, 90239
4-Week:  90245, 90248, 90251, 90252, 90254, 90258, 90259, 90265, 90266, 90267
8-Week:  90280, 90281, 90283, 90289, 90292, 90406, 90410, 90412, 90416, 90420
```

### 2.3 Paired Tissue Completeness
All 30 animals have 100% paired, non-missing transcriptomic profiles across all four primary target depots:
- `SKMGN`: Skeletal muscle, gastrocnemius ($13,774$ normalized genes)
- `SKMVL`: Skeletal muscle, vastus lateralis ($13,973$ normalized genes)
- `WATSC`: Subcutaneous white adipose tissue ($16,764$ normalized genes)
- `BAT`: Brown adipose tissue ($16,154$ normalized genes)

---

## 3. Reconciliation of Cross-Validation Architecture: 20 Repeats vs. 25 Outer Folds

### 3.1 The Observed Discrepancy
In some Stage 4 and Stage 5 narrative descriptions, the cross-validation scheme was referred to as "$5 \times 5$-fold nested cross-validation (25 outer test folds)". However, the underlying analysis output file `results/out_of_fold_predictions.csv` contains $19,800$ rows, reflecting:
$$3 \text{ outcomes} \times 11 \text{ models} \times 20 \text{ repeated CV runs} \times 30 \text{ animals} = 19,800 \text{ predictions}$$
Furthermore, in `scripts/stage3_evaluate_models.py`, `RANDOM_SEEDS` is explicitly defined with **20 seeds**:
```python
RANDOM_SEEDS = [42, 101, 202, 303, 404, 505, 606, 707, 808, 909,
                111, 222, 333, 444, 555, 666, 777, 888, 999, 1234]
```

### 3.2 Methodological Reconciliation
- Each random seed initiates a 5-fold stratified cross-validation split ($N_{\text{train}} = 24, N_{\text{test}} = 6$).
- A single repetition generates 5 test folds.
- The pipeline executed **20 repeated runs of 5-fold cross-validation**, generating:
  $$20 \text{ repeats} \times 5 \text{ folds} = 100 \text{ total outer test folds}$$
- **Why was "25 outer folds" written?** During drafting, "$5 \times 5$" was mistakenly written as shorthand for 5-fold CV, confusing a 5-repeat design ($5 \times 5 = 25$ folds) with the actual 20-repeat design ($20 \times 5 = 100$ folds).
- **Metric Verification:**
  - When pooled out-of-fold metrics are averaged across the first 5 repeats (25 folds), M1 achieves:
    $$\text{RMSE} = 4.499 \pm 0.090 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2 = 0.686 \pm 0.013$$
  - When averaged across **all 20 repeats (100 folds)**, M1 achieves:
    $$\text{RMSE} = 4.480 \pm 0.134 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}, \quad R^2 = 0.688 \pm 0.019$$
- **Definitive Conclusion:** The reported canonical values ($\text{RMSE} = 4.480, R^2 = 0.688$) represent the mean pooled out-of-fold performance across **20 repeated CV runs (100 total outer folds)**.

---

## 4. Phenotypic Baseline Features & Absence of Missing Data

Inspection of `data/processed/analysis_cohort.csv` confirms zero missing data ($0\%$) across all clinical and physiological variables in the $N = 30$ cohort:

| Variable Name | Description | Mean $\pm$ SD | Min – Max | Missing Count |
|---|---|---|---|---|
| `vo2_max_baseline` | Baseline $\text{VO}_{2\text{max}}$ ($\text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) | $68.54 \pm 7.16$ | $54.69$ – $83.80$ | 0 (0.0%) |
| `baseline_weight_grams` | Baseline body weight (g) | $247.61 \pm 76.73$ | $155.20$ – $361.30$ | 0 (0.0%) |
| `pct_body_fat_baseline` | Baseline body fat (%) | $12.63 \pm 1.62$ | $9.10$ – $16.30$ | 0 (0.0%) |
| `pct_body_lean_baseline` | Baseline lean mass (%) | $57.25 \pm 1.68$ | $54.10$ – $60.80$ | 0 (0.0%) |
| `vo2_max_change_verified` | Primary outcome: $\Delta\text{VO}_{2\text{max}}$ | $+2.75 \pm 8.17$ | $-15.46$ – $+18.35$ | 0 (0.0%) |
| `pct_body_fat_change_verified` | Secondary outcome: $\Delta\%\text{ body fat}$ | $-0.53 \pm 2.82$ | $-5.80$ – $+4.50$ | 0 (0.0%) |
| `pct_body_lean_change_verified` | Exploratory outcome: $\Delta\%\text{ lean mass}$ | $+0.69 \pm 2.98$ | $-5.20$ – $+6.90$ | 0 (0.0%) |

All original files in `stage4_manuscript/`, `stage5_peer_review/`, and `stage5_manuscript_revision/` remain untouched and preserved.
