# Ethics, Compliance, and Research Integrity Checklist

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Consortium:** On behalf of the MoTrPAC Research Analysis Working Group  
**Date:** October 2026 (Stage 6 Submission Package)

---

## 1. Animal Research Ethics & Welfare (ARRIVE Guidelines 2.0)

| Requirement | Compliance Status | Specific Evidence / Location in Submission |
|---|---|---|
| **IACUC Approval** | **COMPLIANT** | Protocol approved by consortium IACUC bodies: `[Team Placeholder: IACUC Protocol #XXXXX]`. Documented in Section 2.1. |
| **Animal Care Standards** | **COMPLIANT** | Conducted in accredited facilities following the *Guide for the Care and Use of Laboratory Animals* (8th edition, National Research Council). |
| **Species, Strain & Sex** | **COMPLIANT** | Specifically reported: Fischer 344 inbred rat (*Rattus norvegicus*, strain F344/CDF), 6 months old; exactly balanced by sex (15 females, 15 males in $N = 30$ outcome cohort; 25F/25M in $N = 50$ sequencing cohort). |
| **Euthanasia Method** | **COMPLIANT** | Terminal tissue harvesting under deep anesthesia (~48h post-final exercise bout) in accordance with AVMA Guidelines for the Euthanasia of Animals. |
| **Sample Size Justification & 3Rs** | **COMPLIANT** | Complete-case analysis of existing public data ($N = 30$). Post-hoc analytical power curves documented; 3Rs (Reduction) satisfied by secondary utilization of open consortium data. |

---

## 2. Human Subjects & Clinical Governance (Exclusion Confirmation)

| Domain | Status | Notes |
|---|---|---|
| **Human Participants** | **NOT APPLICABLE** | Study conducted exclusively in laboratory rodents. Zero human subjects involved. |
| **IRB / Ethics Committee** | **NOT APPLICABLE** | No institutional review board approval required for secondary rodent analysis. |
| **Clinical Trial Registration** | **NOT APPLICABLE** | Not a clinical trial (no clinicaltrials.gov identifier required). |
| **Protected Health Information** | **NOT APPLICABLE** | Completely free of HIPAA, GDPR, or human genomic privacy restrictions. |
| **Insulin Sensitivity Scope** | **VERIFIED EXCLUDED** | The manuscript makes zero claims regarding human clinical translation, insulin sensitivity clamps, or glucose tolerance. |

---

## 3. Machine Learning Standards in Biology (DOME Recommendations)

The study was audited against the DOME (Data, Optimization, Model, Evaluation) recommendations (*Nature Methods* 2021;18:1122–1127):

| DOME Pillar | Criterion | Manuscript Implementation | Verification Status |
|---|---|---|---|
| **Data** | Provenance & Splitting | Unique animal identifier (`BID`) partitioning into $N_{\text{train}} = 24$ and $N_{\text{test}} = 6$. Stratified by group $\times$ sex. | **VERIFIED (Zero Leakage)** |
| **Optimization** | Hyperparameter Tuning | Ridge and ElasticNet parameter grids tuned via 3-fold inner cross-validation strictly within training folds. | **VERIFIED** |
| **Model** | Complexity & Architecture | Hierarchical tiers (M0 through M4); linear regularized regression with within-fold PCA (2 PCs per tissue) and sparse ElasticNet. | **VERIFIED** |
| **Evaluation** | Resampling & Metrics | Repeated $5 \times 5$-fold nested cross-validation (25 outer test folds). Primary evaluation via pooled out-of-fold metrics ($\text{RMSE}_{\text{pool}}, R^2_{\text{pool}}$). | **VERIFIED** |
| **Statistical Independence** | Resampling Dependencies | Nadeau-Bengio corrected resampled $t$-test implemented to account for training set overlap ($n_{\text{test}} / n_{\text{train}} = 0.25$). | **VERIFIED** |

---

## 4. Research Integrity, Reproducibility & Disclosures

| Domain | Requirement | Current Manuscript Status |
|---|---|---|
| **Fabrication / Falsification** | Zero data fabrication; all metrics verifiable against raw files. | **CONFIRMED PASS.** 22 empirical claims independently audited in `numerical_consistency_report.csv`. |
| **Selective Reporting (HARKing)** | Full disclosure of negative findings; no post-hoc feature fishing. | **CONFIRMED PASS.** Negative incremental value transparently presented across all tissues. |
| **Plagiarism & Citations** | Original text; all 24 citations verified against PubMed/Crossref. | **CONFIRMED PASS.** Purged of all synthetic references; 100% authentic literature. |
| **Competing Interests** | Mandatory disclosure of financial/non-financial conflicts. | Declared: *"The authors declare no competing financial or non-financial interests."* |
| **Funding Declarations** | Disclosure of supporting grants. | Declared: NIH MoTrPAC Grants `[Team Placeholder: U01-XXXXXX, U24-XXXXXX]`. |
| **FAIR Data Standards** | Findable, Accessible, Interoperable, and Reusable. | Openly accessible via MoTrPAC Data Hub and accompanying GitHub/Zenodo repository. |
