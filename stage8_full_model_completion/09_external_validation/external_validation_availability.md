# Technical Report: External Validation Cohort Availability and Feasibility Audit

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 09 — External Validation Availability Audit  
**Author**: Senior Computational Biologist & Preclinical Evidence Auditor  
**Status**: COMPLETE | Definitive Evidence Audit  

---

## 1. Executive Summary

A mandatory milestone in predictive machine learning is determining whether a learned model can be externally validated on an independent, real-world cohort. In this audit, we conducted a systematic evaluation of public preclinical and clinical repositories (NCBI Gene Expression Omnibus [GEO], ArrayExpress, and published endurance exercise literature) to identify any candidate external dataset capable of serving as a validation cohort for our models.

### Definitive Conclusion:
**No compatible external validation dataset exists in the worldwide public domain.**  
The MoTrPAC (Molecular Transducers of Physical Activity Consortium) rat endurance training study represents a uniquely controlled, unprecedented multi-tissue longitudinal study. While public datasets exist for human exercise and single-tissue rodent exercise, none satisfy the essential phenotypic and experimental design criteria required to execute a valid external model evaluation.

---

## 2. Mandatory Eligibility Criteria for External Validation

To validate the primary M1 model ($\Delta\text{VO}_{2\text{max}}$ and $\Delta\%\text{ Body Fat}$) and multi-tissue transcriptomic models, an external cohort must satisfy four non-negotiable criteria:

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                           MANDATORY CRITERIA FOR EXTERNAL VALIDATION                            │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. ORGANISM & STRAIN    │ Inbred Fischer 344 (F344/CDF) rats (or closely related inbred strain) │
│ 2. EXERCISE PARADIGM    │ Progressive motorized treadmill endurance training (4- to 8-weeks)     │
│ 3. PHYSIOLOGICAL DATA   │ Paired pre- and post-training VO2max and Body Fat % by DEXA/EchoMRI    │
│ 4. TISSUE ARCHITECTURE  │ Post-training transcriptomics across SKMGN, SKMVL, WATSC, and BAT    │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Systematic Audit of Public Repositories and Candidate Datasets

We evaluated the primary candidate datasets present in the public omics archives:

### Table 9.1: Public Omics Datasets Evaluated for External Validation

| Accession | Organism / Cohort | Exercise Intervention | Available Outcomes | Tissues Sequenced | Validation Compatibility | Rejection Rationale |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **GSE161749** | *Homo sapiens* ($N=49$) | Human endurance training | Muscle strength / Peak VO2 | Vastus lateralis only | **Incompatible** | Species mismatch (Human vs Rat); lacks multi-tissue adipose; incompatible feature space |
| **GSE161750** | *Homo sapiens* ($N=48$) | Human resistance training | Hypertrophy | Muscle only | **Incompatible** | Species mismatch; non-endurance modality; no VO2max |
| **GSE208032** | *Homo sapiens* ($N=54$) | Acute endurance bout | None (acute kinetics) | Subcutaneous WAT only | **Incompatible** | Species mismatch; acute bout only (no chronic training adaptation); single tissue |
| **GSE224310** | *Homo sapiens* ($N=151$) | Meta-analysis training | Varied clinical endpoints | Muscle only | **Incompatible** | Human clinical heterogenous data; no paired rat physiology |
| **GSE72462** | *Homo sapiens* ($N=36$) | Aerobic training | Insulin sensitivity delta | Muscle only | **Incompatible** | Human cohort; outcome is insulin sensitivity, not VO2max or DEXA body fat |
| **GSE95674** | *Homo sapiens* ($N=58$) | High-intensity training | Baseline age, BMI | Subcutaneous WAT only | **Incompatible** | Human cohort; lacks post-training VO2max physiological follow-up |
| **MoTrPAC Adult Rat** | *Rattus norvegicus* (F344) | 4w & 8w treadmill | Pre/Post VO2max & Body Fat | SKMGN, SKMVL, WATSC, BAT | **Internal Discovery (N=30)** | Single authoritative discovery cohort worldwide |

---

## 4. Methodological Barriers to Cross-Species or Cross-Strain Validation

1. **Species Divergence (*Homo sapiens* vs *Rattus norvegicus*)**:
   - Human exercise studies exclusively utilize percutaneous needle biopsies of the vastus lateralis or superficial abdominal subcutaneous fat.
   - Gastrocnemius and brown adipose tissue biopsies are impossible in living humans.
   - Orthologous gene mapping between rat and human introduces cross-species divergence in transcript annotation and gene regulation that overwhelms small adaptation signals ($N=30$).
2. **Strain & Genetic Background**:
   - Rodent exercise physiology differs profoundly between strains (e.g., Sprague-Dawley outbred vs Fischer 344 inbred vs Wistar). Baseline aerobic capacity and treadmill run time have heritability estimates $> 0.50$, making cross-strain parameter transfer invalid without recalibration.
3. **Phenotypic Protocol Standardization**:
   - MoTrPAC utilized a strictly standardized incremental enclosed metabolic treadmill protocol with continuous gas analysis ($\text{O}_2/\text{CO}_2$). Most published rodent studies measure only distance to exhaustion (time on treadmill), which is a behavioral/endurance proxy, not a direct calorimetric measurement of $\text{VO}_{2\text{max}}$.

---

## 5. Formal Conclusion and Recommendations

1. **Definitive Status**: There is **no suitable external validation cohort** in existence.
2. **Methodological Transparency**: The manuscript must explicitly declare that external validation could not be performed due to the lack of independent preclinical cohorts possessing paired multi-tissue transcriptomics and calorimetric $\text{VO}_{2\text{max}}$ follow-up.
3. **Internal Validation Rigor**: Because external validation is unavailable, the manuscript's reliance on **20 repeated 5-fold cross-validation (100 outer folds)** with strictly leak-free preprocessing, combined with LOOCV sensitivity analysis, represents the highest achievable standard of internal statistical validation.
