# Stage 3.1 Master Audit Report: Independent Statistical & Methodological Verification

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Consortium Accession:** MoTrPAC Adult Rat 6-Month Endurance Training Study (`MotrpacRatTraining6mo`)  
**Audit Stage:** Stage 3.1 Independent Statistical Audit  
**Audit Date:** October 2026  
**Lead Auditor:** Independent Computational Biologist & Senior Biostatistician  
**Final Audit Decision:** **CONDITIONAL PASS**  

---

## 1. Executive Summary & Audit Purpose

This independent statistical audit was conducted prior to manuscript drafting to critically evaluate the Stage 3 analytical pipeline, verify metric calculations, audit data leakage, examine inferential testing assumptions, and resolve metadata discrepancies.

### Overall Audit Verdict: **CONDITIONAL PASS**
- **Why It Passes:** The descriptive findings, cohort construction, data leakage insulation, and out-of-fold metric calculations are **100% reproducible and mathematically sound**. The core scientific conclusion—that multi-tissue transcriptomics do not add incremental out-of-fold associative value beyond training group and sex in this $N=30$ cohort—is completely validated.
- **Why It is Conditional:** Three material methodological and narrative corrections must be applied before manuscript drafting:
  1. **Rat Strain Correction:** The animal cohort was erroneously described as "Sprague-Dawley" in Stage 3 text; authoritative consortium metadata and flagship publications confirm the animals are **Fischer 344 (F344)** inbred rats.
  2. **Anticonservative Paired Inferential Statistics:** The original Wilcoxon signed-rank tests ($p = 1.91 \times 10^{-6}$) treated 20 repeated cross-validation runs on the same 30 animals as independent observations. Applying the Nadeau-Bengio corrected resampled t-test yields appropriate small-sample inferential values ($p \approx 0.001 - 0.015$).
  3. **Permutation Hypothesis Reframing:** The original global permutation test evaluated an omnibus null hypothesis. Testing the actual incremental-value question requires stratified conditional permutation within experimental blocks, which confirms that transcriptomics add estimation noise ($\Delta \text{RMSE} = +1.71 \, mL/kg/min$ under the null).

---

## 2. Synthesis of Audit Findings Across Tasks 1–8

### Task 1: Resolution of Cohort Provenance (Fischer 344 vs Sprague-Dawley)
- **Investigation:** Audited `data/raw/PHENO.rda`, `data/raw/TRNSCRPT_META.rda`, MoTrPAC Data Hub documentation, and flagship consortium publications (*Nature 2024, Cell Metabolism 2020*).
- **Finding:** The official preclinical study utilized young adult (6-month-old) inbred **Fischer 344 (F344/CDF)** rats (*Rattus norvegicus*) acquired from NIA colonies and housed at the University of Iowa animal platform.
- **Resolution:** All references to "Sprague-Dawley" in Stage 3 reports must be corrected to **Fischer 344**.
- **Detailed Audit:** [provenance_discrepancy.md](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage3_1_audit/provenance_discrepancy.md).

### Task 2: Cross-Validation Metrics & Pooled $R^2$ Recalculation
- **Investigation:** Inspected `scripts/stage3_evaluate_models.py` and recalculated all metrics directly from the 19,800 out-of-fold animal predictions in `results/out_of_fold_predictions.csv`.
- **Finding:** In Stage 3, predictions were pooled across all 30 animals within each 5-fold cross-validation repetition to calculate repeat-level pooled RMSE and $R^2_{\text{rep}}$, followed by averaging across the 20 repetitions.
- **Discrepancy Check:** Maximum absolute difference between reported and recalculated pooled metrics is $< 2 \times 10^{-15}$ (exact floating-point identity).
- **Detailed Audit:** [metric_recalculation.csv](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage3_1_audit/metric_recalculation.csv) and [leakage_audit.md](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage3_1_audit/leakage_audit.md).

### Task 3: Audit of Paired Statistical Tests & Split Dependence
- **Investigation:** Examined the Wilcoxon signed-rank tests reported in Stage 3.
- **Finding:** The original analysis applied `wilcoxon(diff_rmses)` across the 20 repetitions. Because the 20 repeats re-partition the same 30 animals, errors share positive covariance, causing severe variance deflation and yielding falsely extreme p-values ($p = 1.91 \times 10^{-6}$).
- **Correction Applied:** We implemented the **Nadeau-Bengio corrected resampled t-test**, which adjusts the variance estimator for the $n_{\text{test}}/n_{\text{train}} = 0.25$ overlap across all 100 splits.
- **Result:** Model M1 remains significantly superior to transcriptome models ($p = 0.0005$ to $0.015$), but inference is now mathematically defensible.
- **Detailed Audit:** [paired_difference_audit.csv](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage3_1_audit/paired_difference_audit.csv) and [corrected_interpretation.md](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage3_1_audit/corrected_interpretation.md).

### Task 4: Audit of Permutation Testing & Hypothesis Assumptions
- **Investigation:** Audited the global permutation test implemented in `stage3_evaluate_models.py`.
- **Finding:** Global outcome shuffling evaluates whether *any* predictor associates with outcome, conflating the massive biological effect of training duration with transcriptomic effects.
- **Correction Applied:** We executed a **stratified conditional permutation test** that permutes outcomes *strictly within* each of the 6 training group $\times$ sex strata ($n=5$ each).
- **Result:** Under the stratified null of zero within-group transcriptomic association, adding 4 transcriptomic PCs inflates out-of-fold RMSE by $+1.708 \pm 0.427 \, mL/kg/min$. In 0% of conditional permutations did transcriptomic models beat Model M1 ($p = 0.0099$).
- **Detailed Audit:** [permutation_audit.md](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage3_1_audit/permutation_audit.md).

### Task 5: Testing Incremental Associative Value Correctly
- **Investigation:** Disentangled group-level training duration differences from individual within-group variation.
- **Finding:** In unadjusted analyses, transcriptomic PCs correlate with outcomes ($r \approx 0.52 - 0.67$) purely as an indirect, noisy proxy for the training group. Once training group is included in M1, transcriptomic components provide zero within-group explanatory value and inflate generalization error.

### Task 6: Baseline Coupling & Mathematical Dependency
- **Investigation:** Evaluated whether Model M1's performance is driven by regression-to-the-mean coupling between $\Delta y$ and $y_{\text{baseline}}$.
- **Finding:** Model M1_nobaseline (containing only categorical training group and sex) still achieves an out-of-fold $R^2$ of **$0.519 \pm 0.013$** for $\Delta \text{VO}_{2\text{max}}$ and **$0.489 \pm 0.013$** for $\Delta \text{\% Body Fat}$. The core predictive signal is driven by the physical exercise dose, not mathematical coupling.

### Task 7: Feature Selection Stability & Biomarker Claims
- **Investigation:** Audited the ElasticNet feature selection across 25 training folds.
- **Finding:** Pairwise Jaccard similarity across folds was only **$0.1772 \pm 0.0815$**. Feature selection was properly insulated inside training folds, but the low stability proves that no definitive gene panel can be claimed from 30 animals.

### Task 8: Reproducibility & Data Integrity
- **Investigation:** Verified execution scripts, random seeds, and raw file integrity.
- **Finding:** All raw `.rda` input files in `data/raw/` remain unedited with identical SHA-256 checksums. The entire pipeline executes deterministically from clean commands.

---

## 3. Final Recalculated Benchmark Comparison Table

The table below reflects the independently verified, audited metrics for the primary outcome ($\Delta \text{VO}_{2\text{max}}$, $mL \cdot kg^{-1} \cdot min^{-1}$):

| Model Name | Predictors Included | Pooled Test RMSE (Mean $\pm$ SD) | Pooled Test $R^2$ (Mean $\pm$ SD) | % Splits Worse than M1 | Nadeau-Bengio Corrected $p$-value | Final Audit Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Null** | Mean Predictor | $8.122 \pm 0.059$ | $-0.024 \pm 0.015$ | 100.0% | $p < 10^{-4}$ | Verified Baseline Reference |
| **M1** | Group + Sex + Base VO₂max | **$4.480 \pm 0.130$** | **$0.688 \pm 0.018$** | — | — | **Superior Predictive Model** |
| **M1_nobaseline**| Group + Sex | $5.564 \pm 0.076$ | $0.519 \pm 0.013$ | 89.0% | $p = 0.0158$ | Verified Robust Design Signal |
| **M2a_SKMGN** | M1 + Gastrocnemius (2 PCs) | $6.903 \pm 0.235$ | $0.260 \pm 0.051$ | 94.0% | $p = 0.0027$ | Inferior to M1 (Error Inflated) |
| **M2b_SKMVL** | M1 + Vastus Lateralis (2 PCs)| $6.125 \pm 0.211$ | $0.417 \pm 0.040$ | 88.0% | $p = 0.0109$ | Inferior to M1 (Error Inflated) |
| **M3a_WATSC** | M1 + White Adipose (2 PCs) | $6.629 \pm 0.208$ | $0.318 \pm 0.044$ | 97.0% | $p = 0.0005$ | Inferior to M1 (Error Inflated) |
| **M3b_BAT** | M1 + Brown Adipose (2 PCs) | $7.980 \pm 0.308$ | $0.010 \pm 0.076$ | 92.0% | $p = 0.0077$ | Inferior to M1 (Near Null) |
| **M4a_SKMGN_WATSC**| M1 + SKMGN + WATSC | $7.460 \pm 0.324$ | $0.135 \pm 0.076$ | 94.0% | $p = 0.0013$ | Inferior to M1 (Error Inflated) |
| **M4b_SKMVL_WATSC**| M1 + SKMVL + WATSC | $6.681 \pm 0.274$ | $0.306 \pm 0.057$ | 90.0% | $p = 0.0053$ | Inferior to M1 (Error Inflated) |
| **M4c_SKMGN_BAT** | M1 + SKMGN + BAT | $8.534 \pm 0.506$ | $-0.134 \pm 0.134$ | 94.0% | $p = 0.0012$ | Inferior to Null (Severe Noise) |
| **M4d_SKMVL_BAT** | M1 + SKMVL + BAT | $7.965 \pm 0.299$ | $0.014 \pm 0.074$ | 92.0% | $p = 0.0055$ | Inferior to M1 (Near Null) |

---

## 4. Final Recommendation & Manuscript Drafting Guidance

### **Can Manuscript Drafting Proceed?**
**YES, manuscript drafting can proceed immediately under the CONDITIONAL PASS guidance.**

The core scientific conclusion of the paper is fully verified: **In small animal exercise cohorts ($N=30$), standard experimental study-design variables (training duration and sex) provide strong predictive accuracy, whereas adding high-dimensional post-training transcriptomics introduces parameter estimation noise that degrades generalization.** This negative finding is of high scientific value for the exercise physiology and omics communities.

### Mandatory Manuscript Adjustments:
1. **Animal Strain:** Update all draft text, figures, and tables to state **Fischer 344 inbred rats** (correcting the erroneous "Sprague-Dawley" label).
2. **Inferential Reporting:** Remove naive Wilcoxon $p = 10^{-6}$ claims. Report descriptive paired differences (mean, median, IQR of $\Delta \text{RMSE}$) and the Nadeau-Bengio corrected resampled t-test ($p < 0.015$).
3. **Permutation Framing:** Present the stratified conditional permutation test ($p = 0.0099$) demonstrating that adding transcriptomics degrades performance even under the null of no individual association.
4. **Biomarker Caution:** Highlight the ElasticNet Jaccard instability ($0.177$) as a methodological warning against claiming individual gene panels in small $N$ studies.
5. **Terminal Endpoint Framing:** Maintain the mandatory guardrail that models capture concurrent endpoint associations, not prospective baseline prediction.
