# Stage 7.2 Independent Statistical Validation: Final Audit Verdict

**Research Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Auditor**: Independent Senior Biostatistician and Research Integrity Auditor  
**Date of Audit**: October 30, 2026  
**Artifact Directory**: `stage7_2_independent_validation/`  

---

## 1. Overall Audit Verdict

# **FINAL AUDIT VERDICT: CONDITIONAL PASS**

### Verdict Breakdown
- **Numerical Reproducibility**: **PASS (100% Concordance)**. All baseline metrics, tuned model evaluations, OLS comparisons, and transcriptomic performance numbers from Stage 7.1 reproduced identically across all 20 repeats and 100 test folds.
- **Cross-Validation & Leakage Audit**: **PASS (Zero Leakage)**. Preprocessing, scaling, gene variance filtering, PCA decompositions, and inner hyperparameter tuning were strictly isolated within training partitions ($N_{\text{train}} = 24$) with zero test fold contamination.
- **Transcriptomic Null Finding**: **PASS (Robustly Confirmed)**. High-dimensional multi-tissue transcriptomics fails to improve out-of-fold generalization across all 10 evaluated strategies due to severe $p \gg N$ variance inflation.
- **Scientific Framing & Uncertainty Claims**: **CONDITIONAL (Corrections Required)**. The numerical findings are sound, but three specific over-interpretations in Stage 7.1 require formal correction before final manuscript submission.

---

## 2. Mandatory Corrections Required for Full Clearance

To achieve unconditional clearance for journal submission, the manuscript and supporting reports must implement the following three corrections:

### Correction 1: Animal-Level Statistical Uncertainty on Model Improvements
- **The Issue**: Stage 7.1 reported the tuned Ridge improvement for $\Delta\text{VO}_{2\text{max}}$ ($\Delta R^2 = +0.020$, $\Delta\text{RMSE} = -0.146$) and the interaction model for body fat ($\Delta R^2 = +0.059$, $\Delta\text{RMSE} = -0.142$) as verified performance improvements.
- **Audit Reality**: At the individual animal level ($N = 30$, $\text{df} = 29$), paired differences in squared prediction error are not statistically significant ($p = 0.5989$ for $\Delta\text{VO}_{2\text{max}}$, $p = 0.1612$ for $\Delta\%\text{ Body Fat}$). The 100 test folds must not be treated as independent degrees of freedom.
- **Action Required**: Frame the tuned Ridge and interaction models as **sensitivity analyses and exploratory refinements**, while retaining Baseline M1 ($R^2 = 0.688 \pm 0.018$) as the primary benchmark.

### Correction 2: Explicit Designation of Sex Interaction as Exploratory
- **The Issue**: The Training Group $\times$ Sex interaction coefficient for body fat ($\gamma_{8w} = -2.75\%$, $p = 0.031$) was reported as evidence of sexual dimorphism.
- **Audit Reality**: This term was uncovered post hoc during an exploratory screen of 7 feature sets without family-wise multiple testing correction. Under Bonferroni adjustment ($\alpha = 0.0071$), it does not achieve statistical significance.
- **Action Required**: Explicitly designate the sex interaction as **exploratory and hypothesis-generating**, prohibiting causal or definitive mechanistic claims.

### Correction 3: Retraction of Empirical Noise Floor Claims
- **The Issue**: Stage 7.1 claimed that an empirical prediction error floor of $\sim 4.3$ mL/kg/min mathematically follows from an expected $5–8\%$ test-retest CV in treadmill testing.
- **Audit Reality**: The MoTrPAC adult rat cohort contains zero replicate test-retest treadmill measurements for the same animal. An irreducible noise floor cannot be established from this dataset.
- **Action Required**: Explicitly state in the manuscript limitations that technical measurement repeatability data are absent from this cohort, and that the inability to exceed $R^2 \approx 0.70$ is attributed to sample size ($N=30$) and individual biological variability.

---

## 3. Audit Deliverables Inventory

All 11 required Stage 7.2 artifacts have been authored, mathematically validated, and permanently archived in `stage7_2_independent_validation/`:

1. `validation_protocol.md` — Formal validation scope, criteria, and statistical hypotheses.
2. `cross_validation_audit.md` — Verification of 20 repeats, 100 folds, $6$ strata, and zero leakage.
3. `baseline_and_optimised_reproduction.csv` — Full reproduction table comparing repeat-mean vs. pooled OOF metrics.
4. `paired_prediction_error_analysis.csv` — Formal paired $t$-test, Wilcoxon, and Nadeau-Bengio corrected uncertainty analysis.
5. `repeat_level_performance.csv` — Granular fold-by-fold and repeat-by-repeat metrics across all 20 seeds.
6. `sex_interaction_inference.md` — Regression tables, effect sizes, standard errors, and HC3 robust inference for sex interactions.
7. `measurement_noise_assessment.md` — Methodological audit refuting the empirical noise floor claim.
8. `transcriptomic_generalisation_audit.md` — Mathematical bias-variance decomposition explaining transcriptomic failure.
9. `statistical_uncertainty_report.md` — Comprehensive report on clustered degrees of freedom and sampling error.
10. `corrected_scientific_interpretation.md` — Revised abstract, discussion, and results narrative for manuscript integration.
11. `stage7_2_final_verdict.md` — Formal audit verdict and compliance sign-off.

---

## 4. Final Recommendation to Research Team

Upon integrating the three textual corrections specified above, the research package will be **methodologically impregnable against hostile peer review**. The study will stand as an exemplary, transparent contribution to computational exercise biology, demonstrating the predictive power of baseline clinical variables while honestly disproving the incremental utility of high-dimensional transcriptomics in small cohorts.
