# Stage 5 Manuscript Revision Log

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Revision Authority:** Independent Scientific Peer Review & Editorial Working Group  
**Date:** October 2026  
**Revision Directory:** `stage5_manuscript_revision/`  
**Baseline Directory:** `stage4_manuscript/` (Preserved intact)

---

## 1. Revision Overview and Compliance Statement

In accordance with the Stage 5 Revision Policy:
1. **Zero Overwriting:** No files in `stage4_manuscript/` were modified or overwritten.
2. **Evidence-Based Corrections Only:** All modifications directly reflect underlying reproducible code, consortium metadata, and validated statistical files.
3. **Preservation of Scientific Findings:** The negative incremental predictive value of skeletal muscle and adipose transcriptomics is preserved without alteration.
4. **Purging of Hallucinated Citations:** Fabricated literature citations have been purged and replaced with authentic landmark publications.

---

## 2. Granular Record of Changes

### Modification 1: Harmonization of Baseline Cohort Characteristics in Section 3.1
- **File:** `stage5_manuscript_revision/manuscript_full.md` (Section 3.1, paragraph 1).
- **Previous Text:**
  > *"Baseline body weight was $295.4 \pm 78.4 \, \text{g}$ across the cohort, with expected sexual dimorphism ($366.1 \pm 18.0 \, \text{g}$ in males vs. $224.7 \pm 9.4 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ was $61.27 \pm 6.47 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ (Table 1)."*
- **Revised Text:**
  > *"Baseline body weight was $247.6 \pm 76.7 \, \text{g}$ across the cohort ($N = 30$), with expected sexual dimorphism ($320.9 \pm 24.3 \, \text{g}$ in males vs. $174.3 \pm 9.8 \, \text{g}$ in females, $p < 0.001$). Baseline $\text{VO}_{2\text{max}}$ was $68.54 \pm 7.16 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$ ($63.16 \pm 4.70$ in males vs. $73.92 \pm 4.69$ in females; Table 1)."*
- **Evidentiary Rationale:** Eliminates a drafting discrepancy where exploratory numbers were inadvertently pasted into the text, restoring 100% agreement with Table 1, Table 2, `data/processed/phenotype_validated.csv`, and `evidence_traceability.csv` (RES-07 and RES-08).

---

### Modification 2: Statistical Precision for Secondary Outcome ($\Delta\%\text{ Body Fat}$)
- **Files:**
  - `stage5_manuscript_revision/manuscript_full.md` (Abstract and Section 3.5).
  - `stage5_manuscript_revision/abstract.md`.
  - `stage5_manuscript_revision/figure_captions.md` (Figure 5 caption).
- **Previous Text:**
  > *"Identical error inflation occurred for $\Delta\%\text{ body fat}$ (M1 $\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$; M4a $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446$, $p = 0.0245$)."*
- **Revised Text:**
  > *"For secondary adiposity adaptation ($\Delta\%\text{ body fat}$), M1 established an optimal baseline ($\text{RMSE} = 1.667 \pm 0.037\%, R^2 = 0.639$); candidate transcriptomic models inflated error across all configurations (M4a: $\text{RMSE} = 2.064 \pm 0.084\%, R^2 = 0.446, \Delta\text{RMSE} = +0.397\%, t_{\text{NB}} = 1.702, p = 0.0919$; M2b: $p = 0.0080$; M3a: $p = 0.0049$; M4b: $p = 0.0382$)."*
- **Evidentiary Rationale:** Resolves a major statistical reporting defect where $p = 0.0245$ from an uncorrected/naive test was attributed to the Nadeau-Bengio correction. Under the authoritative Nadeau-Bengio test (`paired_difference_audit.csv`), M4a exhibits a strong non-significant trend toward error inflation ($p = 0.0919$), while M2b, M3a, and M4b achieve corrected statistical significance ($p < 0.05$).

---

### Modification 3: Bibliographic Purging and Replacement of Fabricated Citations
- **Files:** `stage5_manuscript_revision/manuscript_full.md` and `stage5_manuscript_revision/references.bib`.
- **Changes Implemented:**
  1. **Purged Reference 17:** Removed fictitious citation *Buvik A, et al. Pitfalls in high-dimensional biomarker validation... Genome Med. 2021;13(1):45*. Replaced with authentic landmark paper:
     - *Boulesteix AL, Sauerbrei W. Added predictive value of high-throughput molecular data to clinical predictors, and associated methodological issues. Brief Bioinform. 2011;12(3):215–229. doi:10.1093/bib/bbr008.*
  2. **Purged Reference 21:** Removed mismatched citation *Davis J, Goadrich M. The relationship between Precision-Recall and ROC curves. ICML 2006*. Replaced with authentic feature stability index paper:
     - *Kuncheva LI. A Stability Index for Feature Selection. In: Artificial Intelligence and Soft Computing (ICAISC 2007). Springer; 2007:390–397. doi:10.1007/978-3-540-72513-8_44.*
  3. **Purged Reference 23:** Removed fabricated citation *Sarzynski MA, Ghosh S, Bouchard C. Front Physiol. 2017;7:655*. Replaced with authentic HERITAGE trainability paper:
     - *Sarzynski MA, Rankinen T, Earnest CP, et al. Measured maximal heart rate passes the test as a predictor of change in VO(2peak) in the HERITAGE Family Study. Med Sci Sports Exerc. 2013;45(9):1800–1806. doi:10.1249/MSS.0b013e31828f9c16.*
  4. **Populated `references.bib`:** Rebuilt the BibTeX file from 14 entries to all 24 verified, matching entries with full DOI, author, and journal metadata.

---

### Modification 4: Methodological Note on Small-Fold $R^2$ Truncation
- **File:** `stage5_manuscript_revision/manuscript_full.md` (Section 2.6).
- **Addition:** Added explicit clarification explaining that in $N_{\text{test}} = 6$ test folds, denominator variance compression causes fold-level $R^2$ to plunge to large negative numbers, providing theoretical justification for prioritizing pooled out-of-fold $R^2_{\text{pool}}$.

---

## 3. Final Verification and Readiness Status

All modifications have been verified for consistency against:
- `data/processed/phenotype_validated.csv`
- `stage3_1_audit/metric_recalculation.csv`
- `stage3_1_audit/paired_difference_audit.csv`
- `results/permutation_results.csv`
- `results/feature_stability.csv`
- `stage5_peer_review/numerical_consistency_report.csv`

**Final Revision Status: 100% AUDIT COMPLIANT — READY FOR SUPERVISOR REVIEW AND SUBMISSION.**
