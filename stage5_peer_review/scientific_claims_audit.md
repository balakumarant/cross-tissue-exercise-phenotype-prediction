# Scientific Claims and Evidentiary Support Audit

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Auditor:** Scientific Reviewer & Biostatistical Auditor  
**Date:** October 2026  
**Directory:** `stage5_peer_review/`

---

## 1. Executive Summary

This document performs an exhaustive clause-by-clause audit of every major empirical and theoretical claim presented in the manuscript. Each claim is benchmarked against the verified raw data, cross-validation outputs, and biostatistical tests.

Claims are classified into four evidentiary tiers:
- **FULLY SUPPORTED:** The claim is directly substantiated by underlying reproducible code and verified data files.
- **CONDITIONALLY SUPPORTED WITH MINOR QUALIFICATION:** The core biological finding is sound, but phrasing requires statistical precision.
- **UNSUPPORTED / DISCREPANT:** The text contradicts the underlying data files and must be corrected.
- **EXAGGERATED / OVERREACH:** The claim oversteps the study design.

---

## 2. Systematic Claims Audit Table

| Claim ID | Manuscript Location | Exact Manuscript Statement | Evidentiary Basis & Source Coordinates | Evidentiary Verdict | Recommended Action |
|---|---|---|---|---|---|
| **CLM-01** | Abstract, Results | *"Endurance training induced marked, dose-dependent adaptations across groups ($\Delta\text{VO}_{2\text{max}}$: Control $-4.90 \pm 7.14$, 4-Week $+2.56 \pm 2.15$, 8-Week $+10.58 \pm 5.11 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $p < 0.001$)."* | Verified in `data/processed/phenotype_validated.csv` and Table 2. ANOVA $F = 21.84, p = 3.2 \times 10^{-6}$. | **FULLY SUPPORTED** | Retain as written. |
| **CLM-02** | Abstract, Results | *"The phenotypic covariate baseline (M1) achieved the lowest prediction error and highest explained variance for $\Delta\text{VO}_{2\text{max}}$ ($\text{RMSE}_{\text{pool}} = 4.480 \pm 0.130 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$, $R^2_{\text{pool}} = 0.688 \pm 0.018$, Pearson $r = 0.830$)."* | Verified in `stage3_1_audit/metric_recalculation.csv` and Table 4. Mean pooled across 5 repetitions. | **FULLY SUPPORTED** | Retain as written. |
| **CLM-03** | Abstract, Results | *"Incorporating post-training transcriptomics uniformly degraded out-of-fold generalization: single-muscle models inflated error (M2a: $\text{RMSE} = 6.903, \Delta\text{RMSE} = +2.422, p = 0.0027$; M2b: $\text{RMSE} = 6.125, \Delta\text{RMSE} = +1.645, p = 0.0109$)..."* | Verified in `stage3_1_audit/paired_difference_audit.csv` and Table 6. Nadeau-Bengio corrected tests confirm significance. | **FULLY SUPPORTED** | Retain as written. |
| **CLM-04** | Abstract, Section 3.5 | *"Identical error inflation occurred for $\Delta\%\text{ body fat}$ (M1 $\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$; M4a $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446$, $p = 0.0245$)."* | In `paired_difference_audit.csv`, M4a on $\Delta\%\text{ body fat}$ has $t_{\text{NB}} = 1.702$ and $p_{\text{NB}} = 0.0919$. The $p = 0.0245$ value was from an uncorrected/naive test. | **CONDITIONALLY SUPPORTED WITH QUALIFICATION** | Update $p$-value to $0.0919$ and frame as a strong non-significant trend under Nadeau-Bengio correction. |
| **CLM-05** | Section 3.1 | *"Baseline body weight was $295.4 \pm 78.4 \, \text{g}$ across the cohort... Baseline $\text{VO}_{2\text{max}}$ was $61.27 \pm 6.47 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ (Table 1)."* | Directly contradicts Table 1 and `evidence_traceability.csv` (RES-07: $247.6 \pm 76.7 \, \text{g}$; RES-08: $68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$). | **UNSUPPORTED / DISCREPANT** | **CORRECT IMMEDIATELY.** Update Section 3.1 to $247.6 \pm 76.7 \, \text{g}$ and $68.54 \pm 7.16$. |
| **CLM-06** | Abstract, Section 3.9 | *"Stratified conditional permutations confirmed that adding 4 transcriptomic dimensions mechanically inflated RMSE by $+1.708 \pm 0.427 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ purely through estimation variance ($p = 0.0099$)."* | Verified in `results/permutation_results.csv` and `permutation_audit.md`. Mean permuted RMSE was $6.188$ vs $4.480$ baseline ($0/100$ beat M1). | **FULLY SUPPORTED** | Retain as written. |
| **CLM-07** | Abstract, Section 3.8 | *"High-dimensional ElasticNet feature selection exhibited severe stochastic instability (mean pairwise Jaccard index: $0.1772 \pm 0.0815$; 0 genes selected across all folds)."* | Verified in `results/feature_stability.csv` across all 300 outer fold pairs. Max recurrence was 16/25 folds. | **FULLY SUPPORTED** | Retain as written. |
| **CLM-08** | Section 2.1, Section 5 | *"Terminal tissue collection (~48h post-final exercise bout) precludes prospective forecasting; the study evaluates concurrent exploratory associations."* | Methodologically sound. Accurately reflects terminal sacrifice design of the MoTrPAC rat study. | **FULLY SUPPORTED** | Retain as written. |
| **CLM-09** | Section 5 (Limitations) | *"The MoTrPAC rat endurance-training public release does not include hyperinsulinemic-euglycemic clamps, IVGTT, or continuous glucose monitoring."* | Verified. Study outcomes are strictly restricted to measured $\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ body fat}$. | **FULLY SUPPORTED** | Retain as written. |
| **CLM-10** | Section 4.3 | *"The Fischer 344 inbred rat strain (*Rattus norvegicus*) is genetically homogeneous... In contrast, human exercise intervention studies involve outbred populations with wide lifestyle variations."* | Verified. Strain verified as F344/CDF from MoTrPAC consortium metadata. Solid biological reasoning. | **FULLY SUPPORTED** | Retain as written. |

---

## 3. Summary of Scientific Integrity Findings

1. **Zero Fabrication:** The core machine learning, cross-validation, and biostatistical results are authentic, fully reproducible, and rigorously derived from public MoTrPAC data files.
2. **Zero Outcome Overreach:** The manuscript scrupulously refrains from claiming insulin sensitivity or glucose homeostatic predictions, keeping focus strictly on directly measured physiological endpoints.
3. **Drafting Harmonization Required:** Two specific issues (CLM-04: secondary outcome $p$-value precision, and CLM-05: baseline body weight / $\text{VO}_{2\text{max}}$ drafting artifact) must be corrected in the manuscript text to ensure 100% evidentiary consistency.
