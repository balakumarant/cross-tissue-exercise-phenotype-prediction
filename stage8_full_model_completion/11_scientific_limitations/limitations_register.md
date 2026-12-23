# Scientific Governance: Comprehensive Methodological Limitations Register

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 11 — Limitations Register  
**Author**: Senior Computational Biologist & Scientific Editor  
**Status**: COMPLETE | Comprehensive Audit  

---

## 1. Executive Summary

Transparent articulation of methodological boundaries, experimental constraints, and analytical assumptions is the hallmark of rigorous scientific inquiry. This register provides an itemized, comprehensive record of the experimental, biological, and statistical limitations governing the MoTrPAC rat exercise adaptation modeling pipeline, along with the specific technical mitigations implemented in Stage 8.

---

## 2. Itemized Limitations Register

### Limitation 1: Sample Size and Statistical Power ($N = 30$)
- **Description**: While MoTrPAC profiled 50 RNA-sequenced rats, 20 were sacrificed at early kinetic intervals (1 week and 2 weeks) without terminal physiological follow-up. Exactly $N=30$ animals completed the required 4-week or 8-week training protocols with paired pre- and post-intervention phenotyping (10 Sedentary Control, 10 4-Week, 10 8-Week; 15 Females, 15 Males).
- **Impact**: In each 5-fold cross-validation split, the training partition comprises $N_{\text{train}} = 24$ animals ($4$ per stratum), providing limited statistical power to detect small effect sizes or multi-way non-linear interactions.
- **Stage 8 Mitigation**:
  1. We strictly avoided over-parameterization by selecting a compact 4-covariate baseline model (**M1**).
  2. We executed 20 repeated cross-validation cycles (100 outer folds) to eliminate random partitioning bias.
  3. We conducted formal hypothesis testing using Nadeau-Bengio variance corrections ($\text{df}=19$) and animal-level paired comparisons ($\text{df}=29$).

### Limitation 2: Post-Intervention Destructive Tissue Sampling
- **Description**: Transcriptomic profiles were derived from tissue samples harvested at terminal sacrifice after 4 or 8 weeks of training. True baseline (pre-training) biopsies for deep skeletal muscle (gastrocnemius) and brown adipose tissue are anatomically destructive and biologically impossible in small rodents without compromising locomotion and survival.
- **Impact**: Post-training transcriptomics reflects the *culminating transcriptional state* of trained tissue (a combination of exercise-induced adaptation, residual metabolic remodeling, and acute recovery), rather than a true *pre-intervention predictive biomarker*.
- **Stage 8 Mitigation**:
  1. We explicitly classify all transcriptomic analyses as **exploratory associative and mechanistic correlates**, not pre-treatment prognostic tests.
  2. We demonstrated empirically that post-training gene expression cannot retroactively predict individual adaptation beyond phenotypic anchors.

### Limitation 3: High-Dimensional Low-Sample Size (HDLSS) Regime
- **Description**: Each tissue transcriptome encompasses $> 15,000$ expressed genes, yielding $p \gg N$ by several orders of magnitude ($p / N_{\text{train}} \approx 625$).
- **Impact**: Unregularized estimators experience severe variance explosion ($\text{Var}(\hat{\boldsymbol{\beta}}) \to \infty$). Even with aggressive variance filtering (top 2,000 IQR genes) and PCA dimensionality reduction, latent components are dominated by tissue-level structural variance and biological sex rather than subtle individual adaptation trajectories.
- **Stage 8 Mitigation**:
  1. We implemented strictly nested feature selection: IQR filtering and PCA transformations were computed exclusively on the 24 training animals in each fold.
  2. We reported the negative predictive findings of transcriptomics transparently, warning against pervasive over-fitting in preclinical omics.

### Limitation 4: Genetic Homogeneity (Inbred Fischer 344 Strain)
- **Description**: The study exclusively utilized inbred Fischer 344 (CDF) rats. Inbred strains are homozygous across virtually all loci, severely suppressing genetic diversity compared to natural, wild-type, or human outbred populations.
- **Impact**: While inbreeding eliminates genetic confounding and ensures high experimental reproducibility, it limits the extent to which findings generalize to genetically diverse populations exhibiting polygenic exercise response variations.
- **Stage 8 Mitigation**:
  1. We explicitly document Fischer 344 provenance across all reports and code.
  2. We forbid direct claim of transferability to outbred rodent stocks or human clinical cohorts.

### Limitation 5: Caloric Intake and Dietary Covariates
- **Description**: Animals were housed in standard vivarium conditions with ad libitum access to standard rodent chow. Individual caloric intake, feeding kinetics, and macronutrient absorption were not monitored continuously via metabolic cages.
- **Impact**: Residual variation in body fat adaptation ($\Delta\%\text{ Body Fat}$) may partly reflect individual differences in ad libitum post-exercise compensatory hyperphagia, which cannot be modeled from the available covariates.
- **Stage 8 Mitigation**:
  1. We incorporated baseline body fat percentage as an anchor covariate, capturing individual baseline metabolic predisposition.
  2. We calibrated prediction intervals to incorporate unmodeled nutritional and metabolic variance.

### Limitation 6: Complete Absence of External Preclinical Validation Cohorts
- **Description**: As established in Section 09, no external dataset in GEO or ArrayExpress possesses paired pre/post $\text{VO}_{2\text{max}}$ treadmill calorimetry and 4-tissue matching RNA-seq in rats.
- **Impact**: Algorithmic generalizability cannot be independently verified on an external cohort from a different laboratory.
- **Stage 8 Mitigation**:
  1. We performed rigorous internal validation using 100-fold repeated CV, LOOCV, and split-conformal calibration.
  2. We provide concrete, protocol-level specifications for future validation studies in Section 11.
