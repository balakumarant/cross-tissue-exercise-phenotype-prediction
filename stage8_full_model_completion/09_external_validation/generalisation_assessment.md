# Technical Report: Generalisation Assessment and Domain Transferability Analysis

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 09 — Generalisation Assessment  
**Author**: Senior Machine Learning Research Scientist & Biostatistician  
**Status**: COMPLETE | Comprehensive Assessment  

---

## 1. Executive Summary

This report establishes the boundaries of model generalizability, domain transferability, and valid translational inference for the predictive models developed on the MoTrPAC Fischer 344 rat cohort. 

While internal cross-validation confirms that the primary physiological model **M1** achieves robust, leakage-free generalization within the defined experimental regime ($R^2 = 0.688 \pm 0.019$ for $\Delta\text{VO}_{2\text{max}}$ and $R^2 = 0.639 \pm 0.017$ for $\Delta\%\text{ Body Fat}$), direct transfer of these models to divergent biological domains carries specific statistical and physiological risks that must be formally articulated.

---

## 2. Generalisability Across Four Biological Domains

### 2.1 Within-Cohort Generalisability (HIGH CONFIDENCE)
- **Domain**: Adult Fischer 344 inbred rats undergoing 4- or 8-week standardized motorized treadmill endurance training.
- **Evidence**: 20 repeated cycles of 5-fold cross-validation (100 independent outer test folds) and Leave-One-Out CV confirm:
  - Prediction error is stable ($\text{RMSE} = 4.48 \pm 0.13$ mL/kg/min).
  - Out-of-fold prediction intervals show exact 90% and 95.7% empirical coverage.
  - Performance does not rely on random split luck or outlier trimming.
- **Verdict**: **VALID & HIGHLY GENERALISABLE** within the target population.

### 2.2 Cross-Strain Rodent Transferability (MODERATE RISK / RECALIBRATION REQUIRED)
- **Domain**: Outbred strains (Sprague-Dawley, Wistar, Long-Evans) or genetically diverse heterogeneous stock (N/NIH-HS).
- **Domain Shift Risks**:
  - Inbred Fischer 344 rats are genetically homozygous and display constrained baseline phenotypic variance compared to outbred rodents.
  - Inherent running motivation and behavioral compliance vary widely across strains. In outbred strains, refusal to run on motorized treadmills can introduce selection bias.
  - Baseline metabolic capacity and running economy differ systematically across strains.
- **Verdict**: The *qualitative architecture* (Group + Sex + Baseline) will hold, but the *quantitative coefficients* ($\hat{\boldsymbol{\beta}}$) cannot be transferred without intercept and baseline slope recalibration.

### 2.3 Cross-Modality Transferability (HIGH RISK / UNVALIDATED)
- **Domain**: Voluntary wheel running, swimming, resistance climbing, or high-intensity interval training (HIIT).
- **Domain Shift Risks**:
  - Motorized treadmill running enforces continuous, progressive mechanical work at predefined velocities and inclinations. In contrast, voluntary wheel running involves intermittent, self-paced nocturnal bursts with high inter-animal volume variability.
  - Swimming introduces severe thermal stress and diving reflexes that alter autonomic output, cardiopulmonary dynamics, and metabolic fuel selection.
- **Verdict**: **NOT SUPPORTED**. The models are strictly calibrated to progressive motorized aerobic treadmill training.

### 2.4 Translational Human Transferability (CONCEPTUAL ONLY / DIRECT INFERENCE PROHIBITED)
- **Domain**: Human clinical exercise interventions.
- **Domain Shift Risks**:
  - Humans exhibit enormous baseline heterogeneity in diet, sleep, lifestyle, medication, and genetic polygenicity that far exceeds controlled laboratory vivarium environments.
  - The relative magnitude of aerobic adaptation in adult rats over 8 weeks (~10–30% increase in $\text{VO}_{2\text{max}}$) requires months to years of dedicated training in adult humans.
  - In humans, post-training biopsies are restricted to single-site needle biopsies (vastus lateralis), precluding multi-tissue gastrocnemius and adipose integration.
- **Verdict**: **PROHIBITED FROM CLINICAL USE**. The models serve as proof-of-concept preclinical benchmarks, not human prognostic algorithms.

---

## 3. The Transcriptomic Generalisation Paradox

A foundational insight of this investigation is the **Transcriptomic Generalisation Paradox**:
1. **Biological Realism**: Post-training transcriptomics provides rich, highly statistically significant biological insight into tissue-specific mitochondrial biogenesis, extracellular matrix remodeling, and lipid oxidation pathways.
2. **Predictive Generalisation Decay**: However, when high-dimensional gene expression features are introduced into prognostic models, out-of-fold test generalization degrades catastrophically ($\Delta R^2 < 0$ in all evaluated configurations).
3. **Statistical Mechanism**: In $N_{\text{train}} = 24$, the ratio $p / N \approx 2000 / 24 \approx 83.3$ causes variance explosion. The model inevitably overfits sample-specific transcriptional noise, impairing its ability to predict adaptation in new animals.

---

## 4. Scientific Claims Boundary Matrix

To protect scientific integrity, manuscript authors must adhere to the following boundary matrix:

| Scientific Claim | Evidentiary Status | Manuscript Permission |
| :--- | :---: | :---: |
| "Baseline aerobic fitness and training duration robustly predict individual $\Delta\text{VO}_{2\text{max}}$ in Fischer 344 rats." | **Supported** ($R^2 \approx 0.69$, $p < 10^{-15}$) | **Permitted (Core Finding)** |
| "Multi-tissue transcriptomics fails to provide statistically significant incremental predictive utility over baseline physiology in this cohort size." | **Supported** ($\Delta R^2 \le 0$, $p \le 0.038$ degradation) | **Permitted (Key Negative Result)** |
| "Baseline body composition is an indispensable predictor of individual body fat reduction." | **Supported** ($p = 0.0147$, $\Delta R^2 = +0.323$) | **Permitted (Secondary Finding)** |
| "We have discovered a validated transcriptomic biomarker signature that predicts exercise response." | **Unsubstantiated / Falsified** | **STRICTLY PROHIBITED** |
| "This machine learning model predicts individual human exercise outcomes." | **Unsubstantiated** | **STRICTLY PROHIBITED** |
| "Hyperparameter tuning pushed the model performance to $R^2 \ge 0.80$." | **Falsified by Data** | **STRICTLY PROHIBITED** |
