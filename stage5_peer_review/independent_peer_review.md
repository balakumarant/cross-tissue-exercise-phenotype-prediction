# Independent Scientific Peer Review Report

**Manuscript Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Authors:** MoTrPAC Research Analysis Working Group  
**Reviewer Role:** Senior Scientific Peer Reviewer, Biostatistician & Computational Biology Editor  
**Date of Review:** October 2026  
**Evaluation Scope:** Full Stage 4 manuscript package, data pipelines, statistical audit trails, tables, and figures  

---

## 1. Reviewer Executive Summary

The evaluated manuscript addresses a central, high-impact question in molecular exercise physiology: whether high-dimensional multi-tissue transcriptomics provides incremental predictive or explanatory value regarding individual exercise training adaptations beyond standard phenotypic covariates and experimental design factors. Using the Molecular Transducers of Physical Activity Consortium (MoTrPAC) adult rat endurance-training cohort, the authors evaluated skeletal-muscle (gastrocnemius, vastus lateralis) and adipose-tissue (subcutaneous white, brown) transcriptomic profiles in conjunction with baseline phenotypes across $N = 30$ adult Fischer 344 rats with complete pre- and post-intervention physiological testing.

The manuscript presents an exceptionally thorough, methodologically transparent, and mathematically rigorous evaluation. The authors report an unequivocal **negative finding**: post-training muscle and adipose transcriptomic additions do not improve out-of-fold generalization error ($\Delta\text{VO}_{2\text{max}}$ or $\Delta\%\text{ body fat}$) and instead significantly inflate prediction error by $36\%$ to $89\%$ due to structural parameter estimation variance in the high-dimensional low-sample size (HDLSS) regime.

The overall study design, leakage-free nested cross-validation, and principled application of the Nadeau-Bengio corrected resampled $t$-test are exemplary and represent a benchmark for reproducible research. However, this independent audit has uncovered **three important issues** that must be resolved prior to journal submission:
1. **Critical Numerical Inconsistency:** In Section 3.1 of `manuscript_full.md`, the reported cohort baseline body weight ($295.4 \pm 78.4 \, \text{g}$) and baseline $\text{VO}_{2\text{max}}$ ($61.27 \pm 6.47 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) directly contradict the verified cohort values in Table 1, Table 2, and `evidence_traceability.csv` ($247.6 \pm 76.7 \, \text{g}$ and $68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$).
2. **Major Statistical Reporting Overstatement:** The abstract and text claim that error inflation for the secondary outcome ($\Delta\%\text{ body fat}$) was uniformly statistically significant under the Nadeau-Bengio correction ($p < 0.05$). Audit of the underlying test results reveals that while M2b ($p = 0.0080$), M3a ($p = 0.0049$), and M4b ($p = 0.0382$) reached significance, M4a ($p = 0.0919$), M2a ($p = 0.1814$), and M3b ($p = 0.0644$) showed non-significant trends under the corrected test.
3. **Critical Reference Verification Failures:** Two cited references (Ref 17: Buvik et al. 2021; Ref 23: Sarzynski et al. 2017) are non-existent/hallucinated literature citations; Ref 21 (Davis & Goadrich 2006) is mismatched (concerns ROC/PR curves rather than feature stability); and 10 manuscript references are missing from `references.bib`.

Addressing these defects will elevate the manuscript to the highest tier of scientific accuracy and integrity.

---

## 2. Evaluation Against Ten Key Scientific Criteria

| # | Scientific Criterion | Detailed Assessment | Verdict |
|---|---|---|---|
| **1** | **Clear Research Question** | The objective is explicitly stated: testing whether post-training single- or paired-tissue transcriptomics provides incremental associative value beyond baseline phenotypic covariates for explaining individual $\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ body fat}$. | **EXCELLENT** |
| **2** | **Study Design Alignment** | The study design (nested CV, within-fold PCA/scaling, group $\times$ sex stratification) aligns cleanly with testing incremental out-of-fold generalization. The cohort flow from $N=147$ to $N=50$ to $N=30$ is fully justified. | **EXCELLENT** |
| **3** | **Interpretation of Terminal Tissue** | Terminal sampling (~48h post-final exercise bout) is correctly framed throughout as an *exploratory associative analysis* of post-intervention adapted states. The authors avoid claiming prospective prognostic forecasting. | **EXCELLENT** |
| **4** | **Association vs. Prediction vs. Causation** | The distinction is scrupulously maintained. The term "prediction" is strictly operationalized as out-of-fold statistical cross-validation, never causal mechanism or clinical forecasting. | **EXCELLENT** |
| **5** | **Adequacy of Sample Size ($N=30$)** | The limitations of $N = 30$ are explicitly modeled. Analytical power curves ($80\%$ power only for $\Delta R^2 \ge 0.22$) and the HDLSS dilemma are thoroughly articulated. | **EXCELLENT** |
| **6** | **Handling of Baseline Covariates** | Training group (duration), sex, and baseline physiological parameters are evaluated via dedicated hierarchical tiers (M0, M1, M1_nobaseline), demonstrating that experimental intervention duration accounts for $51.9\%$–$68.8\%$ of outcome variance. | **EXCELLENT** |
| **7** | **Fair Model Comparisons** | Transcriptomic models (M2–M4) build directly upon the phenotypic baseline (M1), ensuring that any incremental value is isolated to the genomic features. Linear regularization (Ridge, ElasticNet) is matched across tiers. | **EXCELLENT** |
| **8** | **Justification of Negative Finding** | The negative incremental value conclusion is fully justified by out-of-fold RMSE increases, degraded $R^2$, Nadeau-Bengio corrected tests, and conditional permutation tests showing an intrinsic $+1.708 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ estimation variance penalty. | **EXCELLENT** |
| **9** | **Rodent Model Limitations** | The discussion thoroughly contrasts the genetic homogeneity and controlled environment of inbred Fischer 344 rats with outbred, genetically heterogeneous human populations (e.g., HERITAGE Family Study). | **EXCELLENT** |
| **10** | **Absence of Insulin Sensitivity Data** | The authors explicitly state that MoTrPAC rodent data lack hyperinsulinemic-euglycemic clamp or glucose tolerance assays, avoiding any metabolic overreach. | **EXCELLENT** |

---

## 3. Detailed Audit of Specific Deficiencies

### Deficiency 1: Numerical Discrepancy Between Section 3.1 Prose and Table 1 (Critical)
- **Observed Problem:** In `stage4_manuscript/manuscript_full.md` (Section 3.1, paragraph 1):
  > *"Baseline body weight was $295.4 \pm 78.4 \, \text{g}$ across the cohort, with expected sexual dimorphism ($366.1 \pm 18.0 \, \text{g}$ in males vs. $224.7 \pm 9.4 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ was $61.27 \pm 6.47 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ (Table 1)."*
- **Audit Verification:** Inspection of Table 1 (`table1_cohort_characteristics.csv`), Table 2, `data/processed/phenotype_validated.csv`, and `evidence_traceability.csv` (RES-07 and RES-08) confirms that for the $N = 30$ outcome modeling cohort:
  - Baseline Body Weight = **$247.6 \pm 76.7 \, \text{g}$** (Females: $174.3 \pm 9.8 \, \text{g}$; Males: $320.9 \pm 24.3 \, \text{g}$).
  - Baseline $\text{VO}_{2\text{max}}$ = **$68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$** (Females: $73.9 \pm 4.7$; Males: $63.2 \pm 4.7$).
- **Impact:** This is a drafting discrepancy where earlier exploratory numbers were inadvertently pasted into the text. This directly undermines internal consistency if uncorrected.
- **Required Remediation:** Correct the text of Section 3.1 in the manuscript revision to align exactly with Table 1 and `evidence_traceability.csv`.

### Deficiency 2: Overstatement of Statistical Significance for $\Delta\%\text{ Body Fat}$ (Major)
- **Observed Problem:** In the Abstract and Section 3.5, the manuscript states:
  > *"Identical error inflation occurred for $\Delta\%\text{ body fat}$ (M1 $\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$; M4a $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446$, $p = 0.0245$)."*
  And Figure 5 caption states that all models showed $p < 0.05$ under the Nadeau-Bengio correction.
- **Audit Verification:** Inspection of `stage3_1_audit/paired_difference_audit.csv` reveals:
  - For M4a vs. M1 on $\Delta\%\text{ body fat}$: Mean $\Delta\text{RMSE} = +0.397\%, t_{\text{NB}} = 1.702$, and **$p_{\text{NB}} = 0.0919$** (uncorrected $t$-test $p = 8.3 \times 10^{-14}$).
  - For M2a vs. M1: Mean $\Delta\text{RMSE} = +0.305\%, t_{\text{NB}} = 1.346$, and **$p_{\text{NB}} = 0.1814$**.
  - For M2b vs. M1: Mean $\Delta\text{RMSE} = +0.436\%, t_{\text{NB}} = 2.706$, and **$p_{\text{NB}} = 0.0080$** (Significant).
  - For M3a vs. M1: Mean $\Delta\text{RMSE} = +0.456\%, t_{\text{NB}} = 2.878$, and **$p_{\text{NB}} = 0.0049$** (Significant).
  - For M4b vs. M1: Mean $\Delta\text{RMSE} = +0.423\%, t_{\text{NB}} = 2.100$, and **$p_{\text{NB}} = 0.0382$** (Significant).
- **Impact:** The $p = 0.0245$ value was drawn from an uncorrected or fold-level non-parametric test. Stating that M4a achieved $p = 0.0245$ under the Nadeau-Bengio correction is inaccurate.
- **Required Remediation:** Clarify that for $\Delta\%\text{ body fat}$, M2b, M3a, and M4b exhibited statistically significant error inflation under the conservative Nadeau-Bengio test ($p < 0.05$), while M4a showed a substantial trend toward error inflation ($p = 0.0919$). This nuanced reporting actually strengthens the authors' credibility.

### Deficiency 3: Reference Verification and Fabricated Citations (Critical)
- **Observed Problem:**
  - Reference 17 (*Buvik A, et al. Pitfalls in high-dimensional biomarker validation... Genome Med. 2021;13(1):45*) does not exist in scientific indexing databases.
  - Reference 23 (*Sarzynski MA, Ghosh S, Bouchard C. Genomic and transcriptomic predictors of response in the HERITAGE Family Study. Front Physiol. 2017;7:655*) is a fabricated citation. (Article 7:655 in Frontiers in Physiology is an unrelated study by Neyroud et al.).
  - Reference 21 (*Davis J, Goadrich M. The relationship between Precision-Recall and ROC curves. ICML 2006*) is a real publication, but it addresses PR vs. ROC curves, not feature selection stability.
  - `references.bib` contains only 14 entries, leaving 10 manuscript references unrepresented in the BibTeX database.
- **Impact:** Fabricated and mismatched references are unacceptable in peer-reviewed scientific literature and will trigger immediate rejection by journal editors.
- **Required Remediation:**
  - Remove fabricated references 17 and 23. Replace them with verified landmark citations (e.g., Boulesteix & Sauerbrei 2011 on high-dimensional validation traps, and genuine HERITAGE papers by Bouchard et al. or Sarzynski et al.).
  - Replace the Davis & Goadrich citation with genuine feature stability literature (e.g., Kuncheva 2007 or Nogueira et al. JMLR 2018).
  - Populate `references.bib` with 100% verified, matching BibTeX records for every cited manuscript reference.

---

## 4. Classification of Issues

- **Critical:**
  1. Correct Section 3.1 baseline body weight and baseline $\text{VO}_{2\text{max}}$ to match Table 1, Table 2, and validated data.
  2. Purge fabricated/mismatched references (Refs 17, 21, 23) and build a complete, verified 24-item `references.bib`.
- **Major:**
  1. Revise secondary outcome statistical descriptions for $\Delta\%\text{ body fat}$ to accurately differentiate models reaching $p < 0.05$ (M2b, M3a, M4b) from those showing non-significant error inflation trends (M4a, $p = 0.0919$; M2a, $p = 0.1814$) under the Nadeau-Bengio test.
  2. Update Figure 5 caption and Abstract text to reflect the exact Nadeau-Bengio $p$-values.
- **Minor:**
  1. Clarify in Methods Section 2.6 the distinction between pooled out-of-fold $R^2_{\text{pool}}$ and fold-averaged $R^2_{\text{fold}}$, noting that fold-averaged $R^2$ suffers from mathematical truncation in $N_{\text{test}} = 6$ folds.
  2. Harmonize rounding precision to two or three decimal places across text and tables.
- **Optional:**
  1. Provide a supplementary correlation matrix between phenotypic covariates and transcriptomic principal components to visually reinforce biological multicollinearity.

---

## 5. Reviewer Recommendation

**Verdict: READY AFTER MINOR REVISION (B)**  
*(Minor Revision in terms of scientific workflow: requires no rerunning of ML models or data pipelines, but mandates strict textual, numerical, and bibliographic corrections).*

The empirical findings, data processing, nested cross-validation scripts, and core statistical conclusions are unimpeachable and fully reproducible. Once the three identified deficiencies are remediated in a dedicated revision directory (`stage5_manuscript_revision/`), the manuscript will be fully prepared for supervisor review and high-impact journal submission.
