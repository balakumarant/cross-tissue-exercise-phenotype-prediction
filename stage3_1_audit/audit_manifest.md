# Stage 3.1 Audit Manifest & Reproducibility Documentation

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Audit Stage:** Stage 3.1 Independent Statistical Audit  
**Date:** October 2026  
**Auditor:** Independent Computational Biology & Biostatistical Auditor  
**Status:** FULLY DOCUMENTED & PERSISTED  

---

## 1. Audit Script Inventory

- `scripts/stage3_1_run_audit.py`:
  - Directly loads `results/out_of_fold_predictions.csv` and `results/model_comparison.csv`.
  - Recalculates pooled repeat-level and fold-level RMSE, MAE, $R^2$.
  - Executes paired difference analysis comparing M1 against all comparison models across all 100 splits.
  - Implements the Nadeau-Bengio corrected resampled t-test to correct for repeated cross-validation dependence.
  - Exports `stage3_1_audit/metric_recalculation.csv` and `stage3_1_audit/paired_difference_audit.csv`.

---

## 2. Audit Output Deliverables

| File Path | Description | Audit Status |
| :--- | :--- | :---: |
| `stage3_1_audit/audit_summary.md` | Master independent audit report & final decision | COMPLETE |
| `stage3_1_audit/provenance_discrepancy.md` | Rat strain provenance resolution (Fischer 344) | COMPLETE |
| `stage3_1_audit/metric_recalculation.csv` | Independent recalculation of all CV metrics | COMPLETE |
| `stage3_1_audit/paired_difference_audit.csv` | Paired differences with Nadeau-Bengio corrected tests | COMPLETE |
| `stage3_1_audit/permutation_audit.md` | Audit of permutation testing and stratified conditional analysis | COMPLETE |
| `stage3_1_audit/leakage_audit.md` | Formal audit of data leakage and split insulation | COMPLETE |
| `stage3_1_audit/corrected_interpretation.md` | Scientific interpretation and inferential corrections | COMPLETE |
| `stage3_1_audit/audit_manifest.md` | This file; execution environment & artifact index | COMPLETE |

---

## 3. Preservation of Historical Artifacts

In accordance with strict reproducible research standards:
- **Zero Raw Data Overwritten:** All files in `data/raw/` remain bit-for-bit identical to their original downloads (SHA-256 hashes preserved).
- **Zero Stage 2 / Stage 3 Files Modified:** All files in `data/processed/`, `reports/`, `results/`, and `figures/` remain intact and unedited.
- **Dedicated Audit Namespace:** All Stage 3.1 findings, recalculations, and corrected metrics are archived exclusively within `stage3_1_audit/`.
