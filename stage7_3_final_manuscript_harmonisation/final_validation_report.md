# Stage 7.3 Final Validation & Quality Control Report

**Research Project**: Multi-Tissue Transcriptomic Associations with Exercise Adaptation: An Exploratory Analysis of Aerobic Capacity and Adiposity Changes in the MoTrPAC Rat Cohort  
**Auditor**: Senior Biostatistical & Research Integrity Auditor  
**Date**: October 30, 2026  
**Artifact Directory**: `stage7_3_final_manuscript_harmonisation/`  

---

## 1. Executive Quality Control Verdict

# **FINAL AUDIT VERDICT: PASS**

### Verification Summary
Following the complete harmonisation of manuscript text, tables, figures, and abstract in accordance with the Stage 7.2 independent statistical audit, all prior conditional requirements have been fully satisfied. The manuscript package is 100% mathematically consistent, free of data leakage, methodologically conservative, and fully aligned with high standards of research integrity.

```
====================================================================================================
                               STAGE 7.3 QUALITY CONTROL CHECKLIST
====================================================================================================
 [x] 1. Primary M1 Model Preserved as Benchmark:                PASS (M1 R² = 0.688, RMSE = 4.480)
 [x] 2. Regularization Tuning Labeled Sensitivity Analysis:     PASS (Tuned R² = 0.708, p = 0.5989)
 [x] 3. Sex Interaction Discrepancy Resolved:                  PASS (Unstandardized -2.75%, std -1.025)
 [x] 4. Sex Interaction Labeled Post-Hoc & Exploratory:         PASS (p_adj > 0.05; animal p = 0.1612)
 [x] 5. Unsupported Measurement Noise Claims Removed:          PASS (Replaced with audited limitation)
 [x] 6. Transcriptomic Negative Finding Defended Accurately:    PASS (p >> N variance inflation confirmed)
 [x] 7. Biological Relevance Nuance Explicitly Preserved:       PASS (Omics relevance vs prognostic utility)
 [x] 8. Clustered CV Degrees of Freedom Clarified:              PASS (df=29 animal; df=19 Nadeau-Bengio)
 [x] 9. Scientific Language Sanitized:                          PASS (No "unimpeachable" or "100% accuracy")
 [x] 10. Complete Traceability Across Tables, Figures & Text:   PASS (100% numerical concordances verified)
====================================================================================================
```

---

## 2. Granular Audit Checks & Evidence Traceability

### Check 1: No Conflicting Coefficients
- **Verification**: In `stage7_3_final_manuscript_harmonisation/coefficient_discrepancy_resolution.md` and across all manuscript sections, the interaction term for 8-week training in males is explicitly differentiated into:
  1. **Unstandardized Natural Units**: $\hat{\gamma}_{8w \times \text{male}} = -2.75\%$ ($\text{SE} = 1.20\%, \ 95\%\text{ CI: } [-5.23\%, -0.27\%], \ t = -2.30, \ p = 0.0310$).
  2. **Standardized Covariates (Z-Score)**: $\beta^* = -1.025$ ($\text{SE} = 0.446, \ t = -2.295, \ p = 0.0310$).
  3. **Standardized Ridge Regularized ($\alpha = 0.5$)**: $\beta^*_{\text{Ridge}} = -1.051$.
- **Status**: **PASS**. Zero numerical conflicts remain between detailed tables and narrative text.

### Check 2: Removal of Unsupported Noise Floor Claims
- **Verification**: All claims that a 5–8% test-retest CV mathematically limits out-of-fold $R^2$ or dictates an empirical prediction floor of $\sim 4.3$ mL/kg/min have been completely excised from the manuscript text, abstract, and limitations.
- **Audited Replacement Text**:
  > *"Replicate test-retest measurements were not available in this cohort; therefore, an empirical measurement-error floor could not be directly estimated from the data. The evaluated models did not achieve an out-of-fold $R^2 \ge 0.80$, reflecting the fundamental constraints of cohort size ($N = 30$, $N_{\text{train}} = 24$), substantial metric sampling variance ($\text{SE}_{R^2} \approx 0.03$), and individual biological response variation."*
- **Status**: **PASS**. Fully compliant with empirical dataset boundaries.

### Check 3: Scientific Language Sanitization
- **Verification**: The manuscript was scanned for dogmatic or unscientific terminology.
  - Confirmed absence of: *"100% accuracy"*, *"unimpeachable"*, *"definitively proves"*, *"mathematically impossible"*, *"biologically unattainable"*, *"validated sex-specific mechanism"*.
  - Confirmed active presence of conservative framing: *"exploratory association"*, *"out-of-fold performance"*, *"incremental predictive value"*, *"hypothesis-generating"*, *"small outcome-complete cohort"*, *"statistically indistinguishable from sampling noise"*.
- **Status**: **PASS**. Professional, measured scientific tone throughout.

### Check 4: Cross-Validation & Statistical Inference Harmonisation
- **Verification**: The cross-validation architecture is documented with complete fidelity:
  - Exactly 20 repeated runs of 5-fold cross-validation ($100$ outer test folds, $N_{\text{train}} = 24, N_{\text{test}} = 6$ per fold, $6$ strata).
  - Explicit distinction between repeat-mean metrics, pooled consensus OOF predictions, animal-level paired $t$-tests ($\text{df} = 29$), and Nadeau-Bengio corrected repeated-CV tests ($\text{df} = 19$).
  - No treatment of 100 folds as independent observations.
- **Status**: **PASS**. Eliminates statistical pseudo-replication risks.

---

## 3. Compliance and Ethical Declaration

This independent audit confirms that:
1. No journal acceptance, supervisor approval, institutional sign-off, or ethics clearance has been fabricated or prematurely asserted. Placeholders are clearly marked for research team execution.
2. No data points were removed, trimmed, or altered to manipulate performance metrics.
3. Negative predictive findings are honestly reported and scientifically defended.

**Final Clearance**: The Stage 7.3 harmonized package is formally approved with a rating of **PASS**.
