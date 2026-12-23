# Code Availability Statement

**Manuscript Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Consortium:** On behalf of the MoTrPAC Research Analysis Working Group

---

### Formal Statement for Manuscript & Submission Portals

All computational code, machine learning pipelines, cross-validation scripts, statistical audit suites, and figure rendering workflows developed for this study are fully open source, transparent, and reproducible:
- **Source Code Repository:** [Team Placeholder: https://github.com/YourOrganization/MoTrPAC-MultiTissue-Prediction]
- **Archival Release DOI:** [Team Placeholder: doi:10.5281/zenodo.XXXXXXX]
- **Software License:** MIT License (or Apache License 2.0), permitting unrestricted academic and commercial reuse with attribution.
- **Programming Language & Core Dependencies:** Python 3.10+, utilizing standard scientific computing libraries: `numpy` ($\ge 1.24.0$), `pandas` ($\ge 2.0.0$), `scipy` ($\ge 1.10.0$), `scikit-learn` ($\ge 1.3.0$), `matplotlib` ($\ge 3.7.0$), and `seaborn` ($\ge 0.12.0$).

The repository is structured to enable push-button end-to-end computational reproduction from normalized expression matrices to all published tables and 300 DPI figures in under two minutes without requiring proprietary software, specialized GPU environments, or external API keys.

---

### Pipeline Script Inventory

| Script File | Functional Role in Pipeline | Primary Output Artifacts |
|---|---|---|
| `scripts/stage2_process_motrpac_data.py` | Validates animal-level matching, applies CPM filtering, and normalizes counts. | `data/cohorts/verified_30_animal_outcome_cohort.csv` |
| `scripts/stage3_evaluate_models.py` | Executes $5 \times 5$-fold nested cross-validation across tiers M0–M4, PCA, and ElasticNet. | `results/model_comparison.csv`, `results/out_of_fold_predictions.csv` |
| `scripts/stage3_1_audit_pipeline.py` | Computes Nadeau-Bengio corrected resampled $t$-tests and audits pooling vs. fold averaging. | `stage3_1_audit/metric_recalculation.csv`, `stage3_1_audit/paired_difference_audit.csv` |
| `scripts/stage4_generate_manuscript_figures.py` | Renders publication-grade figures (Figures 1–7) at 300 DPI resolution. | `stage6_submission_package/figures/fig1` to `fig7.png` |
| `scripts/create_manuscript_tables.py` | Exports all manuscript summary tables into formatted Markdown and CSV files. | `stage6_submission_package/tables/table1` to `table7.csv` |
| `scripts/create_evidence_traceability.py` | Compiles the verifiable audit matrix mapping text claims to raw coordinates. | `stage6_submission_package/evidence_traceability.csv` |

Complete installation and execution instructions are documented in [`reproducibility_README.md`](file:///c:/Users/LENOVO/Downloads/roomsplat-main/stage5_manuscript_revision/reproducibility_README.md).
