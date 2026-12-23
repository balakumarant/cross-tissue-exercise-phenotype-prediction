# Quality Control Report: Phenotypic and Physiological Outcomes (Phase C)

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Status:** VALIDATED / COMPLETED  
**Input Files:** `data/raw/PHENO.rda`  
**Output Files:** `data/processed/phenotype_validated.csv` (50 rows)  

---

## 1. Variable Dictionary

The table below documents the phenotypic variables extracted, validated, and harmonized for the 50 RNA-sequenced MoTrPAC rats.

| Standardized Name | Raw PHENO Column | Measurement Stage | Units | Data Type | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `animal_bid` | `bid` | Baseline | String | Categorical | Biobank ID, unique animal identifier. |
| `animal_pid` | `pid` | Baseline | Integer / String | Categorical | Subject participant tracking ID. |
| `sex` | `key.anirand.gender` | Baseline | String | Binary | Biological sex (`male`, `female`). |
| `training_group` | `key.anirand.group` | Baseline | String | Categorical | Experimental cohort (`control`, `1w`, `2w`, `4w`, `8w`). |
| `baseline_weight_grams` | `calculated.variables.deathtime_weight` / test weights | Baseline (wk 0) | Grams ($g$) | Continuous | Animal weight measured prior to exercise intervention. |
| `vo2_max_baseline` | `vo2_max_1` | Pre-training (wk 0) | $mL \cdot kg^{-1} \cdot min^{-1}$ | Continuous | Peak oxygen consumption during baseline graded treadmill test. |
| `vo2_max_post_training` | `vo2_max_2` | Post-training (wk 4 or 8) | $mL \cdot kg^{-1} \cdot min^{-1}$ | Continuous | Peak oxygen consumption during post-intervention graded treadmill test. |
| `vo2_max_change_reported`| `calculated.variables.vo2_max_change` | Change ($\Delta$) | $mL \cdot kg^{-1} \cdot min^{-1}$ | Continuous | MoTrPAC consortium-calculated VO₂max change score. |
| `vo2_max_change_verified`| Independent calculation | Change ($\Delta$) | $mL \cdot kg^{-1} \cdot min^{-1}$ | Continuous | Independently calculated change ($\text{vo2\_max\_2} - \text{vo2\_max\_1}$). |
| `pct_body_fat_baseline` | `nmr_fat_1` | Pre-training (wk 0) | Percentage ($\%$) | Continuous | Baseline body fat percentage measured by EchoMRI/NMR. |
| `pct_body_fat_post_training`| `nmr_fat_2` | Post-training (wk 4 or 8) | Percentage ($\%$) | Continuous | Post-intervention body fat percentage measured by EchoMRI/NMR. |
| `pct_body_fat_change_reported`| `calculated.variables.pct_body_fat_change` | Change ($\Delta$) | Percentage ($\%$) | Continuous | Consortium-calculated body fat percentage change score. |
| `pct_body_fat_change_verified`| Independent calculation | Change ($\Delta$) | Percentage ($\%$) | Continuous | Independently calculated change ($\text{nmr\_fat\_2} - \text{nmr\_fat\_1}$). |
| `pct_body_lean_baseline` | `nmr_lean_1` | Pre-training (wk 0) | Percentage ($\%$) | Continuous | Baseline lean body mass percentage measured by EchoMRI/NMR. |
| `pct_body_lean_post_training`| `nmr_lean_2` | Post-training (wk 4 or 8) | Percentage ($\%$) | Continuous | Post-intervention lean body mass percentage measured by EchoMRI/NMR. |
| `pct_body_lean_change_verified`| Independent calculation | Change ($\Delta$) | Percentage ($\%$) | Continuous | Independently calculated change ($\text{nmr\_lean\_2} - \text{nmr\_lean\_1}$). |
| `blood_lactate_baseline_post`| `blactate_end_2` (battery 1) | Pre-training (wk 0) | $mmol / L$ | Continuous | Peak blood lactate immediately following baseline treadmill test. |
| `blood_lactate_followup_post`| `blactate_end_2` (battery 2) | Post-training (wk 4 or 8) | $mmol / L$ | Continuous | Peak blood lactate immediately following post-intervention treadmill test. |
| `lactate_change_verified`| Independent calculation | Change ($\Delta$) | $mmol / L$ | Continuous | Change in peak blood lactate accumulation. |

---

## 2. Discrepancy Analysis: Independent vs Reported Values

To eliminate any risk of unverified derived fields, all consortium-provided change variables were audited against raw pre- and post-intervention measurements across all 30 follow-up animals:

$$\Delta_{\text{calculated}} = \text{Value}_{\text{post}} - \text{Value}_{\text{baseline}}$$

$$\text{Discrepancy} = \left| \Delta_{\text{calculated}} - \Delta_{\text{consortium}} \right|$$

| Variable | Number Audited | Max Absolute Discrepancy | Numerical Identity Status |
| :--- | :---: | :---: | :--- |
| $\Delta \text{VO}_{2\text{max}}$ | 30 | $9.77 \times 10^{-15} \, mL/kg/min$ | **EXACT MATCH** (floating point epsilon) |
| $\Delta \text{\% Body Fat}$ | 30 | $1.11 \times 10^{-15} \, \%$ | **EXACT MATCH** (floating point epsilon) |
| $\Delta \text{\% Lean Mass}$ | 30 | $5.77 \times 10^{-15} \, \%$ | **EXACT MATCH** (floating point epsilon) |
| $\Delta \text{Blood Lactate}$ | 30 | $1.78 \times 10^{-15} \, mmol/L$ | **EXACT MATCH** (floating point epsilon) |

**Conclusion:** All reported change scores are mathematically identical to the difference between follow-up and baseline tests.

---

## 3. Statistical Distributions: Complete Sequenced Cohort ($N=50$)

| Variable | $N$ Available | Mean | SD | Median | IQR | Min | Max |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `baseline_weight_grams` | 50 | 239.30 | 74.17 | 229.55 | 138.50 | 150.40 | 361.30 |
| `vo2_max_baseline` | 50 | 68.24 | 6.00 | 67.59 | 7.05 | 54.69 | 83.80 |
| `pct_body_fat_baseline` | 50 | 12.96 | 1.75 | 12.65 | 2.30 | 9.10 | 17.80 |
| `pct_body_lean_baseline` | 50 | 57.49 | 2.16 | 57.20 | 3.25 | 53.10 | 61.60 |
| `blood_lactate_baseline_post` | 50 | 10.33 | 2.95 | 10.00 | 4.40 | 4.50 | 16.20 |

---

## 4. Statistical Distributions: Eligible Outcome Cohort ($N=30$)

The 30 animals with complete post-training follow-up measurements (10 in 4w, 10 in 8w, 10 in sedentary control) display the following outcome and covariate properties:

| Variable | Stage | Mean | SD | Median | IQR | Min | Max |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **VO₂max** ($mL/kg/min$) | Baseline | 68.54 | 7.16 | 68.69 | 9.53 | 54.69 | 83.80 |
| | Post-training | 71.29 | 8.72 | 72.54 | 14.66 | 52.64 | 84.06 |
| | **Change ($\Delta$)** | **+2.75** | **8.17** | **+2.80** | **7.51** | **-15.46** | **+18.35** |
| **Body Fat** ($\%$) | Baseline | 12.63 | 1.62 | 12.60 | 2.15 | 9.10 | 16.30 |
| | Post-training | 12.10 | 2.48 | 12.05 | 4.28 | 6.50 | 16.20 |
| | **Change ($\Delta$)** | **-0.53** | **2.82** | **-0.40** | **3.77** | **-5.80** | **+4.50** |
| **Lean Mass** ($\%$) | Baseline | 57.25 | 1.68 | 57.20 | 2.45 | 54.10 | 60.80 |
| | Post-training | 57.94 | 2.53 | 58.50 | 3.98 | 52.70 | 63.70 |
| | **Change ($\Delta$)** | **+0.69** | **2.98** | **+1.10** | **3.87** | **-5.20** | **+6.90** |
| **Body Weight** ($g$) | Baseline | 247.61 | 76.73 | 234.50 | 146.97 | 155.20 | 361.30 |
| **Blood Lactate** ($mmol/L$) | Post-Test Baseline | 9.61 | 3.10 | 8.90 | 4.83 | 4.50 | 15.50 |
| | Post-Test Followup | 9.62 | 2.53 | 9.35 | 3.30 | 4.10 | 14.20 |

---

## 5. Stratified Analysis: Biological Plausibility and Group Effects

### By Training Group (Dose-Response Structure)

| Outcome / Metric | Sedentary Control ($N=10$) | 4-Week Trained ($N=10$) | 8-Week Trained ($N=10$) |
| :--- | :---: | :---: | :---: |
| Baseline VO₂max ($mL/kg/min$) | $68.05 \pm 9.89$ | $68.74 \pm 6.22$ | $68.83 \pm 5.30$ |
| Follow-up VO₂max ($mL/kg/min$) | $63.15 \pm 6.37$ | $71.31 \pm 6.11$ | $79.41 \pm 4.53$ |
| **$\Delta \text{VO}_{2\text{max}}$ Change** | **$-4.90 \pm 7.14$** | **$+2.56 \pm 2.15$** | **$+10.58 \pm 5.11$** |
| Baseline Body Fat ($\%$) | $12.66 \pm 1.50$ | $13.11 \pm 0.90$ | $12.12 \pm 2.21$ |
| Follow-up Body Fat ($\%$) | $14.55 \pm 1.17$ | $12.15 \pm 1.49$ | $9.61 \pm 1.66$ |
| **$\Delta \text{\% Body Fat}$ Change** | **$+1.89 \pm 1.62$** | **$-0.96 \pm 1.73$** | **$-2.51 \pm 3.00$** |
| Baseline Body Weight ($g$) | $259.99 \pm 84.13$ | $231.17 \pm 69.00$ | $251.68 \pm 81.52$ |

#### Biological Interpretation:
1. **Dose-Response Adaptation:** The $\Delta \text{VO}_{2\text{max}}$ shows a monotonic progression across training doses:
   $$\text{Control } (-4.90) < 4\text{w } (+2.56) < 8\text{w } (+10.58)$$
2. **Control Group Phenotype:** Sedentary cage-bound rats exhibited physiological deconditioning and age-related adiposity gains over the 8-week intervention window, confirming that the negative change in control animals is biologically genuine.
3. **Adiposity Loss:** Fat percentage shows reciprocal reduction:
   $$\text{Control } (+1.89\%) > 4\text{w } (-0.96\%) > 8\text{w } (-2.51\%)$$

### By Biological Sex

| Variable | Females ($N=15$) | Males ($N=15$) |
| :--- | :---: | :---: |
| Baseline Weight ($g$) | $174.31 \pm 9.78$ | $320.91 \pm 24.25$ |
| Baseline VO₂max ($mL/kg/min$) | $73.92 \pm 4.69$ | $63.16 \pm 4.70$ |
| Follow-up VO₂max ($mL/kg/min$) | $75.20 \pm 7.26$ | $67.38 \pm 8.49$ |
| $\Delta \text{VO}_{2\text{max}}$ Change | $+1.28 \pm 9.45$ | $+4.22 \pm 6.64$ |
| Baseline Body Fat ($\%$) | $11.55 \pm 1.19$ | $13.71 \pm 1.25$ |
| Follow-up Body Fat ($\%$) | $12.19 \pm 1.85$ | $12.01 \pm 3.06$ |
| $\Delta \text{\% Body Fat}$ Change | $+0.64 \pm 2.21$ | $-1.69 \pm 2.95$ |

#### Biological Interpretation:
- Male rats are significantly heavier ($320.91\,g$ vs $174.31\,g$, $p < 10^{-12}$) and have higher baseline adiposity ($13.71\%$ vs $11.55\%$).
- Female rats display higher mass-adjusted aerobic capacity at baseline ($73.92$ vs $63.16\,mL/kg/min$).
- **Stratification Necessity:** Any predictive or association modeling MUST account for biological sex and baseline weight as mandatory covariates.

---

## 6. Missingness Analysis and Structural Cohort Partition

Of the 50 RNA-sequenced rats, exactly 20 animals lack follow-up physiological testing:
- **1-Week Trained ($N=10$):** Sacrificed at day 7 post-intervention initiation.
- **2-Week Trained ($N=10$):** Sacrificed at day 14 post-intervention initiation.

The study protocol scheduled the intermediate/post-training aerobic battery (`vo2_max_2` and EchoMRI) after 4 weeks and 8 weeks of treadmill training. Consequently, the 1-week and 2-week cohorts were sacrificed before the follow-up testing timepoint. This is an unavoidable structural constraint of the experimental design. 

The analysis cohort for outcome prediction/association is therefore definitively fixed at **$N=30$**.
