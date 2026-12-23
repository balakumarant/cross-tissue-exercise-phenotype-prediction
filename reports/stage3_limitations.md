# Stage 3 Scientific Limitations & Methodological Guardrails

**Study Title:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Date:** October 2026  
**Auditor:** Computational Biologist, Biostatistician, and Bioethics Auditor  
**Status:** MANDATORY LIMITATIONS FRAMEWORK  

---

## 1. Overview

Scientific transparency requires rigorous documentation of study constraints. In accordance with the Stage 3 scientific mandate, all manuscripts, abstracts, presentations, and technical reports derived from this analysis MUST acknowledge the following fundamental limitations.

---

## 2. Fundamental Study Limitations

### 1. Terminal Tissue Collection vs Prospective Baseline Prediction
- **Reality:** All skeletal muscle and adipose tissues were collected **post-mortem at sacrifice** (approximately 48 hours after the final training bout). There were **no baseline tissue biopsies**.
- **Implication:** It is methodologically impossible to claim that these models predict prospective training adaptation from pre-intervention baseline molecular states.
- **Enforced Guardrail:** The study must strictly be characterized as an **exploratory analysis of concurrent associative states**—evaluating how the post-training molecular landscape corresponds to individual physiological changes.

### 2. Severe Dimensionality Bottleneck ($N=30$ vs $P > 13,000$)
- **Reality:** While the multi-tissue transcriptomics dataset contains over $13,000$ to $16,800$ expressed transcripts per tissue, only $N=30$ animals completed both baseline and follow-up physiological testing.
- **Implication:** The ratio of observations to features ($N/P < 0.002$) precludes unregularized high-dimensional discovery.
- **Empirical Confirmation:** Even when using low-dimensional PCA representations, the addition of transcriptomic features increased out-of-fold prediction error and degraded out-of-fold $R^2$ due to estimation variance.
- **Biomarker Instability:** ElasticNet gene selection yielded a pairwise Jaccard similarity of only **$0.177$** across cross-validation folds, demonstrating that individual gene rankings in this cohort are largely unstable and cannot be interpreted as a definitive biomarker panel.

### 3. Complete Absence of Independent External Validation
- **Reality:** No independent, external public dataset of adult rats undergoing standardized endurance treadmill training with paired multi-tissue transcriptomics and validated $\Delta \text{VO}_{2\text{max}}$ exists in the public domain.
- **Implication:** All performance metrics reported are cross-validated estimates derived from the same 30 animals. They cannot establish generalizability to other rat cohorts, laboratories, exercise protocols, or mouse/human studies.

### 4. Protocol Attrition & Early-Sacrifice Exclusions ($N=20$)
- **Reality:** Exactly 20 of the 50 sequenced rats (the 1-week and 2-week training cohorts) were sacrificed at days 7 and 14. MoTrPAC scheduled intermediate/follow-up physiological testing only at 4 weeks and 8 weeks.
- **Implication:** These 20 animals lacked follow-up VO₂max and NMR body composition scans and had to be excluded from primary outcome modeling. Imputing outcomes across differing training durations would have introduced fatal synthetic bias.

### 5. Absence of 4-Week Sedentary Controls
- **Reality:** All 10 sedentary control animals were housed in sedentary cages for 8 weeks before sacrifice. There was no 4-week sedentary control cohort.
- **Implication:** While the 8-week trained animals have age-matched sedentary controls, the 4-week trained animals do not have a dedicated 4-week sedentary control arm. Any age-related changes occurring between week 4 and week 8 cannot be completely separated from training duration without model-based adjustment.

### 6. Non-Generalizability to Humans & Clinical Populations
- **Reality:** This study evaluated young adult Sprague-Dawley rats running on motorized treadmills under strict laboratory housing and diet control.
- **Implication:** No claim of clinical applicability, therapeutic efficacy, diagnostic utility, or direct translation to human exercise physiology, diabetes, or metabolic disease can be made.

### 7. Non-Causal Nature of Concurrent Associations
- **Reality:** A statistical association between an endpoint transcriptomic profile and a physiological change score does not establish that the transcripts caused or mediated the physiological change.
- **Implication:** Endpoint gene expression reflects a mixture of chronic structural adaptation, acute residual transcriptional recovery from the final exercise bout, and systemic metabolic feedback.
