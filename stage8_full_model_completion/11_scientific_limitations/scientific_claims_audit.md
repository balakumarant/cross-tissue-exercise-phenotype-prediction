# Research Integrity Audit: Scientific Claims Traceability Matrix

**Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Stage**: Stage 8 — Full Model Completion and Independent Technical Validation  
**Component**: Section 11 — Scientific Claims Audit  
**Author**: Independent Research Integrity Auditor & Senior Biostatistician  
**Status**: AUDITED & SIGNED OFF  

---

## 1. Scope and Objective

This audit verifies that every scientific statement, mechanistic hypothesis, and statistical performance claim intended for the manuscript is strictly supported by reproducible, leak-free empirical evidence generated in Stage 8. Any claim lacking rigorous statistical substantiation or exhibiting unwarranted extrapolation is identified, rejected, or rescoped.

---

## 2. Scientific Claims Traceability Matrix

### Table 11.1: Detailed Audit of Manuscript Scientific Claims

| Claim ID | Manuscript Scientific Claim | Mathematical Formulation | Evidentiary Basis (Stage 8 Artifact) | Empirical Value / Test Result | Audit Verdict | Final Manuscript Directive |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **C1** | **Primary Aerobic Predictive Accuracy**: Compact physiological baseline model (M1) predicts individual $\Delta\text{VO}_{2\text{max}}$ with substantial out-of-fold accuracy. | $\mathbb{E}[R^2_{\text{CV}}] \approx 0.69$ | `03_primary_model/primary_model_metrics.csv` | Repeat Mean $R^2 = 0.6882 \pm 0.0187$<br>Repeat Mean $\text{RMSE} = 4.4805 \pm 0.1335$<br>Pooled $R^2 = 0.6918$ ($r = 0.8396$) | **FULLY SUPPORTED** | **Approved as Primary Benchmark**. Explicitly state that $68.8\%$ of variance is explained out-of-fold. |
| **C2** | **Secondary Adiposity Accuracy**: Model M1 predicts individual percentage body fat changes ($\Delta\%\text{ Body Fat}$) with high precision. | $\mathbb{E}[R^2_{\text{CV}}] \approx 0.64$ | `03_primary_model/primary_model_metrics.csv` | Repeat Mean $R^2 = 0.6393 \pm 0.0166$<br>Repeat Mean $\text{RMSE} = 1.6668 \pm 0.0381\%$ | **FULLY SUPPORTED** | **Approved as Secondary Benchmark**. Confirms cross-phenotypic efficacy. |
| **C3** | **Transcriptomic Predictive Futility**: High-dimensional post-training transcriptomics fails to provide statistically significant incremental predictive utility over M1. | $\Delta R^2_{\text{tx}} \le 0$<br>$p_{\text{paired}} \ge 0.05$ | `04_transcriptomic_models/transcriptomic_model_comparison.csv`<br>`08_statistical_validation/model_comparison_tests.csv` | All 11 transcriptomic models show negative $\Delta R^2$ ($-0.005$ to $-0.629$).<br>Degradation is statistically significant ($p = 0.0004$ Nadeau-Bengio). | **FULLY SUPPORTED** | **Approved as Central Negative Result**. Must be highlighted to prevent HDLSS overfitting in future omics trials. |
| **C4** | **Indispensability of Baseline Phenotype**: Baseline physiological state explains substantial adaptive variation beyond training group and sex. | $R^2_{\text{M1}} > R^2_{\text{Group+Sex}}$<br>$p_{\text{ablation}} < 0.05$ | `05_robustness/robustness_results.csv`<br>`08_statistical_validation/model_comparison_tests.csv` | Removing baseline causes $R^2$ collapse from $0.706 \to 0.533$ ($\Delta\text{VO}_{2\text{max}}$) and $0.683 \to 0.360$ ($\Delta\%\text{BF}$).<br>Paired $t$-test $p = 0.0147$, Nadeau-Bengio $p < 10^{-15}$. | **FULLY SUPPORTED** | **Approved**. Demonstrates the biological Law of Initial Values in exercise adaptation. |
| **C5** | **Absence of Sex-Specific Adaptive Divergence**: While males and females differ in baseline absolute capacity, their relative adaptation slopes follow parallel trajectories. | $\hat{\beta}_{\text{sex} \times \text{group}} \approx 0$<br>$p_{\text{interaction}} > 0.05$ | `05_robustness/robustness_results.csv`<br>`08_statistical_validation/model_comparison_tests.csv` | Regularized interaction models yield identical $R^2$ ($0.706$ and $0.683$).<br>Animal paired test $p = 0.6685$. | **FULLY SUPPORTED** | **Approved**. Conclude that endurance training adaptation exhibits conserved sexual parallelism. |
| **C6** | **Tuned Ridge Superiority Claim**: Lowering Ridge regularization to $\alpha=0.1$ establishes a statistically confirmed predictive improvement. | $R^2_{\alpha=0.1} > R^2_{\alpha=1.0}$<br>($p < 0.05$) | `08_statistical_validation/model_comparison_tests.csv` | $\Delta\text{RMSE} = -0.010$ mL/kg/min.<br>Animal paired $t$-test $p = 0.7970$<br>Wilcoxon $p = 0.8236$<br>Nadeau-Bengio $p = 0.1317$ | **UNSUPPORTED / REJECTED** | **PROHIBITED from claiming predictive superiority**. Must be reported solely as a sensitivity analysis. |
| **C7** | **Optimisation to $R^2 \ge 0.80$**: The small cohort data can support an $R^2 \ge 0.80$ without data leakage. | $R^2 \ge 0.80$ | `03_primary_model/primary_model_metrics.csv`<br>`05_robustness/robustness_results.csv` | Maximum leak-free out-of-fold $R^2$ is $0.707 \pm 0.014$. Forcing higher $R^2$ requires target leakage. | **FALSIFIED BY DATA** | **STRICTLY PROHIBITED**. Honest reporting of best defensible result ($R^2 \approx 0.69$) enforced. |
| **C8** | **Clinical Human Translatability**: The model is immediately applicable as a prognostic tool for human cardiac rehabilitation. | Cross-species domain transfer | `09_external_validation/generalisation_assessment.md` | Models trained on inbred Fischer 344 rats under motorized treadmill exercise cannot transfer to free-living humans. | **UNSUBSTANTIATED EXTRAPOLATION** | **STRICTLY PROHIBITED**. Must state translational limitations clearly in the Discussion. |

---

## 3. Mandatory Manuscript Phrasing Guidelines

To align with this audit, manuscript text must incorporate the following standardized phrasings:

1. **Primary Model Performance**:
   > *"In 20 repeated cycles of 5-fold cross-validation (100 outer test folds), a parsimonious regularized linear model incorporating training duration, biological sex, and baseline fitness (Model M1) explained 68.8% of the out-of-fold variance in individual $\Delta\text{VO}_{2\text{max}}$ (repeat-mean RMSE = 4.481 ± 0.134 mL/kg/min; repeat-mean $R^2 = 0.688 \pm 0.019$) and 63.9% of the variance in $\Delta\%\text{ Body Fat}$ (repeat-mean RMSE = 1.667 ± 0.038%; repeat-mean $R^2 = 0.639 \pm 0.017$)."*
2. **Transcriptomic Role**:
   > *"Despite comprehensive profiling of four metabolic tissues (gastrocnemius, vastus lateralis, subcutaneous white adipose, and brown adipose), high-dimensional transcriptomic features failed to provide incremental predictive value beyond baseline physiology (all transcriptomic configurations exhibited $\Delta R^2 \le 0$ relative to M1). While molecular profiles reflect the systemic biochemical response to exercise, severe variance inflation under high-dimensional low-sample-size constraints ($N_{\text{train}} = 24$, $p > 15,000$) precluded predictive prognostic utility."*
3. **Sensitivity Analysis**:
   > *"Hyperparameter tuning across regularization penalties ($\alpha \in [0.001, 100.0]$) demonstrated high stability, with optimal penalization yielding minor nominal changes that were statistically indistinguishable from baseline (animal-level paired $p = 0.797$ for $\Delta\text{VO}_{2\text{max}}$)."*
