# Cohort Flow and Attrition Report (Phase D)

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Status:** VALIDATED / COMPLETED  
**Output Files:** `data/processed/analysis_cohort.csv` (50 rows)  

---

## 1. Cohort Attrition Diagram

```mermaid
flowchart TD
    A["Total MoTrPAC Rat Phenotype Cohort<br><b>N = 147 Animals</b><br>(Adult Endurance Study Phenotype Registry)"] -->|Excluded: N = 97<br>No RNA-seq profiling in 6mo endurance dataset| B["Multi-Tissue RNA-Seq Sequenced Animals<br><b>N = 50 Animals</b><br>(25 Females, 25 Males)"]
    
    B -->|Verified Complete Multi-Tissue RNA-Seq<br>SKMGN: 50/50, SKMVL: 50/50<br>WATSC: 50/50, BAT: 50/50| C["Paired 4-Tissue Transcriptomics Cohort<br><b>N = 50 Animals</b><br>(100% Complete Tissue Profiles)"]
    
    C -->|Excluded: N = 20 Animals<br>Early sacrifice at Wk 1 (N=10) or Wk 2 (N=10)<br>No mid/post-intervention physiology battery| D["Excluded from Outcome Modeling<br><b>N = 20 Animals</b><br>(10 Females, 10 Males)"]
    
    C -->|Included: Complete Follow-up Outcomes<br>Post-training VO₂max & EchoMRI Body Fat<br>Control (N=10), 4w (N=10), 8w (N=10)| E["Final Validated Analysis Cohort<br><b>N = 30 Animals</b><br>(15 Females, 15 Males)"]
    
    E --> F["Model M1: Covariates Only (N = 30)"]
    E --> G["Model M2: Covariates + Muscle (N = 30)"]
    E --> H["Model M3: Covariates + Adipose (N = 30)"]
    E --> I["Model M4: Covariates + Muscle + Adipose (N = 30)"]
```

---

## 2. Step-by-Step Sample Attrition Table

| Step | Cohort Definition | Total Animals | Female | Male | Control | 1w | 2w | 4w | 8w | Cumulative Excluded | Reason for Exclusion / Retention |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | **Total Phenotype Registry** (`PHENO.rda`) | 147 | 73 | 74 | 29 | 30 | 30 | 29 | 29 | 0 | All registered rats in the adult 6-month endurance training study. |
| **1** | **Multi-Tissue RNA-Seq Profiled** (`TRNSCRPT_META.rda`) | 50 | 25 | 25 | 10 | 10 | 10 | 10 | 10 | 97 | 97 animals were not allocated to the multi-tissue transcriptomic cohort (used for other omics, acute bouts, or phenotyping-only). |
| **2** | **Complete 4-Tissue Profile** (`SKMGN`, `SKMVL`, `WATSC`, `BAT`) | 50 | 25 | 25 | 10 | 10 | 10 | 10 | 10 | 0 | 0 animals excluded; all 50 sequenced rats have complete data across all four target tissues. |
| **3** | **Baseline Physiology Complete** (VO₂max & Body Fat) | 50 | 25 | 25 | 10 | 10 | 10 | 10 | 10 | 0 | All 50 sequenced animals completed baseline treadmill testing and NMR body composition scans. |
| **4** | **Post-Intervention Physiology Complete** (Follow-up Tests) | 30 | 15 | 15 | 10 | 0 | 0 | 10 | 10 | 20 | **20 animals excluded:** 1-week ($N=10$) and 2-week ($N=10$) cohorts were sacrificed before the scheduled 4-week/8-week follow-up tests. |
| **5** | **Final Validated Analysis Cohort** | **30** | **15** | **15** | **10** | **0** | **0** | **10** | **10** | **0** | **Eligible for M1, M2, M3, and M4 association models.** |

---

## 3. Analysis of Excluded Animals ($N=20$)

The 20 excluded animals fall into two exact subsets:
1. **1-Week Training Cohort ($N=10$; 5 Females, 5 Males):**
   - Protocol: Completed familiarization + 5 days of treadmill running; sacrificed at day 7.
   - Available data: Full baseline physiological tests, baseline body weight, and terminal RNA-seq for all 19 tissues.
   - Missing data: Post-training VO₂max (`vo2_max_2`), post-training NMR body composition (`nmr_fat_2`).
   - Exclusion category: `Early_Sacrifice_No_Followup_Physiology_Tests`.

2. **2-Week Training Cohort ($N=10$; 5 Females, 5 Males):**
   - Protocol: Completed familiarization + 10 days of treadmill running; sacrificed at day 14.
   - Available data: Full baseline physiological tests, baseline body weight, and terminal RNA-seq for all 19 tissues.
   - Missing data: Post-training VO₂max (`vo2_max_2`), post-training NMR body composition (`nmr_fat_2`).
   - Exclusion category: `Early_Sacrifice_No_Followup_Physiology_Tests`.

### Methodological Justification
Imputing missing follow-up physiology for 1w and 2w animals would introduce major synthetic bias because their training dose was terminated weeks before the 4w and 8w endpoints. These 20 animals are strictly excluded from outcome modeling, but their expression profiles remain archived in `data/processed/` for potential secondary un-supervised expression benchmarking or early-adaptation contrast studies.

---

## 4. Final Validated Cohort Balance ($N=30$)

The 30 eligible animals display a perfectly balanced orthogonal experimental design:

| Group | Females | Males | Total | Training Duration | Follow-up Timing |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Sedentary Control** | 5 | 5 | 10 | 0 weeks (cage control) | Week 8 |
| **4-Week Trained** | 5 | 5 | 10 | 4 weeks treadmill endurance | Week 4 |
| **8-Week Trained** | 5 | 5 | 10 | 8 weeks treadmill endurance | Week 8 |
| **Total Analysis Cohort** | **15** | **15** | **30** | — | — |

This balanced $3 \times 2$ block design (3 training groups $\times$ 2 sexes, with $n=5$ per cell) ensures that cross-validation folds can be stratified simultaneously across sex and training status.
