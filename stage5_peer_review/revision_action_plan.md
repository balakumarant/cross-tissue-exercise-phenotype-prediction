# Comprehensive Manuscript Revision Action Plan

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Lead Author & Editor:** Biostatistical Review & Editorial Working Group  
**Date:** October 2026  
**Directory:** `stage5_peer_review/`

---

## 1. Executive Summary

This action plan defines the step-by-step remediation procedures required to transition the Stage 4 manuscript package into a publication-ready Stage 5 revision package. In strict accordance with the Stage 5 Revision Policy, **no Stage 4 files will be overwritten**. All corrected files will be authored directly into a dedicated directory:
`stage5_manuscript_revision/`

---

## 2. Action Items Stratified by Severity

### Critical Action Items

#### Item C1: Synchronize Section 3.1 Baseline Numbers with Table 1 and Data
- **Target File:** `stage5_manuscript_revision/manuscript_full.md` (Section 3.1, paragraph 1).
- **Current Deficient Text:**
  > *"Baseline body weight was $295.4 \pm 78.4 \, \text{g}$ across the cohort, with expected sexual dimorphism ($366.1 \pm 18.0 \, \text{g}$ in males vs. $224.7 \pm 9.4 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ was $61.27 \pm 6.47 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ (Table 1)."*
- **Corrected Evidence-Based Text:**
  > *"Baseline body weight was $247.6 \pm 76.7 \, \text{g}$ across the cohort ($N = 30$), with expected sexual dimorphism ($320.9 \pm 24.3 \, \text{g}$ in males vs. $174.3 \pm 9.8 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ was $68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($63.16 \pm 4.70$ in males vs. $73.92 \pm 4.69$ in females; Table 1)."*
- **Evidentiary Basis:** Table 1, Table 2, `data/processed/phenotype_validated.csv`, and `evidence_traceability.csv` (RES-07 and RES-08).

#### Item C2: Purge Fabricated and Mismatched References
- **Target Files:** `stage5_manuscript_revision/manuscript_full.md` and `stage5_manuscript_revision/references.bib`.
- **Action Steps:**
  1. **Purge Reference 17** (Fabricated citation: *Buvik et al. Genome Med 2021*). Replace with authentic landmark publication:
     - *Boulesteix AL, Sauerbrei W. Added predictive value of high-throughput molecular data to clinical predictors. Brief Bioinform. 2011;12(3):215–229. doi:10.1093/bib/bbr008.*
  2. **Purge Reference 21** (Mismatched citation: *Davis & Goadrich ICML 2006* on PR/ROC curves). Replace with genuine feature selection stability landmark:
     - *Kuncheva LI. A stability index for feature selection. In: Artificial Intelligence and Soft Computing (ICAISC 2007). Springer; 2007:390–397. doi:10.1007/978-3-540-72513-8_44.*
  3. **Purge Reference 23** (Fabricated volume/page combination: *Sarzynski et al. Front Physiol 2017;7:655*). Replace with authentic HERITAGE trainability publication:
     - *Sarzynski MA, Rankinen T, Earnest CP, et al. Measured maximal heart rate passes the test as a predictor of change in VO(2peak) in the HERITAGE Family Study. Med Sci Sports Exerc. 2013;45(9):1800–1806. doi:10.1249/MSS.0b013e31828f9c16.*
  4. **Populate `references.bib`:** Rebuild the file so that all 24 manuscript references are represented with complete, accurate BibTeX records.

---

### Major Action Items

#### Item M1: Accurately Report Secondary Outcome Resampled Statistical Significance
- **Target Files:**
  - `stage5_manuscript_revision/manuscript_full.md` (Abstract and Section 3.5).
  - `stage5_manuscript_revision/abstract.md`.
  - `stage5_manuscript_revision/figure_captions.md` (Figure 5 caption).
- **Current Deficient Text:**
  > *"Identical error inflation occurred for $\Delta\%\text{ body fat}$ (M1 $\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$; M4a $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446$, $p = 0.0245$)."*
- **Corrected Evidence-Based Text:**
  > *"A consistent pattern of error inflation occurred for $\Delta\%\text{ body fat}$ (M1 $\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$; M4a $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446, \Delta\text{RMSE} = +0.397\%$). Under the Nadeau-Bengio corrected resampled $t$-test, significant error inflation was observed for vastus lateralis (M2b: $t_{\text{NB}} = 2.706, p = 0.0080$), subcutaneous white adipose (M3a: $t_{\text{NB}} = 2.878, p = 0.0049$), and paired VL+fat (M4b: $t_{\text{NB}} = 2.100, p = 0.0382$), while gastrocnemius (M2a: $p = 0.1814$) and paired primary gastrocnemius+fat (M4a: $t_{\text{NB}} = 1.702, p = 0.0919$) exhibited strong, non-significant trends toward error inflation."*
- **Evidentiary Basis:** `stage3_1_audit/paired_difference_audit.csv`.

---

### Minor Action Items

#### Item m1: Methodological Elucidation of Small-Fold $R^2$ Truncation
- **Target File:** `stage5_manuscript_revision/manuscript_full.md` (Section 2.6).
- **Action:** Add a brief explanatory sentence clarifying why fold-averaged $R^2$ values are severely depressed in $N_{\text{test}} = 6$ folds due to denominator variance compression, justifying pooled out-of-fold $R^2_{\text{pool}}$ as the authoritative metric.

#### Item m2: Harmonize Precision of Standard Errors
- **Target File:** `stage5_manuscript_revision/manuscript_full.md` (Section 3.3).
- **Action:** Standardize the reported SEs for M1 ($4.480 \pm 0.130$ and $R^2 = 0.688 \pm 0.018$) across all sections.

---

### Optional Action Items

#### Item O1: Supplementary Traceability Mapping
- **Target File:** `stage5_manuscript_revision/evidence_traceability.csv`.
- **Action:** Retain and update the evidence traceability matrix in the revision folder, adding a cross-reference column noting the Section 3.1 and $p$-value corrections.

---

## 3. Implementation Workflow

1. Create target directory: `stage5_manuscript_revision/` and subdirectories (`tables/`, `figures/`).
2. Copy unchanged figures and tables from `stage4_manuscript/` to preserve complete package integrity.
3. Apply targeted textual and bibliographic corrections to `manuscript_full.md`, `abstract.md`, `figure_captions.md`, `references.bib`, and supporting documents.
4. Generate `revision_log.md` detailing every line, paragraph, and citation modified.
5. Produce `stage5_final_verdict.md` delivering the final verdict.
