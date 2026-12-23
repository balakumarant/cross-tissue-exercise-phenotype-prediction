# Stage 7.3 Statistical Reporting Decisions & Methodological Rationale

**Document Purpose**: Formal record of biostatistical reporting decisions adopted for the final harmonized manuscript, establishing rigorous standards for cross-validation aggregation, inference testing, and uncertainty representation.

---

## 1. Reporting Framework for Cross-Validation Performance

In evaluating 20 repeated runs of 5-fold cross-validation ($100$ outer test folds on $N = 30$ animals), performance metrics must be reported with precision to avoid confusing partitioning variance with population sampling variance.

### Decision Matrix for Metric Presentation
| Metric Concept | Mathematical Definition | Purpose in Manuscript | Primary Reporting Format |
| :--- | :--- | :--- | :--- |
| **Repeat-Mean Performance** | $\overline{\text{RMSE}} = \frac{1}{20} \sum_{r=1}^{20} \text{RMSE}_r$<br>$\text{SD}_{\text{RMSE}} = \text{std}(\text{RMSE}_r)$ | **Primary benchmark summary**: Quantifies typical complete-cohort performance across random split initializations. | $\text{RMSE} = 4.48 \pm 0.13$ mL/kg/min<br>$R^2 = 0.688 \pm 0.018$ |
| **Pooled Out-of-Fold Performance** | $\text{RMSE}_{\text{pooled}} = \sqrt{\frac{1}{N} \sum_{i=1}^{30} (y_i - \bar{\hat{y}}_i)^2}$ | **Consensus animal prediction**: Performance of the ensembled prediction averaged across all 20 seeds per animal. | $\text{RMSE} = 4.46$ mL/kg/min<br>$R^2 = 0.692$ |
| **Animal-Level Paired Testing** | $d_i = \text{MSE}_{i, \text{M1}} - \text{MSE}_{i, \text{Cand}}$<br>Paired $t$-test on $N = 30$ ($\text{df} = 29$) | **Primary inferential test**: Determines whether an individual animal's prediction error is reliably reduced. | $t = 0.53, p = 0.599$ ($\Delta\text{VO}_{2\text{max}}$)<br>$t = 1.44, p = 0.161$ ($\Delta\%\text{Fat}$) |
| **Nadeau-Bengio Corrected CV Test** | $\text{Var}_{\text{NB}} = (\frac{1}{100} + \frac{6}{24}) S^2$<br>$t_{\text{NB}}$ on $R = 20$ ($\text{df} = 19$) | **Split-consistency test**: Evaluates whether the candidate model consistently outperforms across CV splits, correcting for fold overlap. | $t_{\text{NB}} = -2.11, p = 0.048$ ($\text{VO}_2$)<br>$t_{\text{NB}} = -9.66, p < 0.0001$ ($\text{Fat}$) |

---

## 2. Prohibition on Treating 100 Folds as Independent Observations

### Rationale
In repeated cross-validation, test sets across repeats overlap substantially (each animal appears in 20 distinct test folds). Treating $100$ folds as independent samples falsely inflates the effective degrees of freedom from $29$ to $99$, underestimating the standard error of model differences by $\approx 45\%$ and producing spurious statistical significance.

### Reporting Policy
- **Mandatory**: In the manuscript Methods and Results, explicitly state that fold-level observations are clustered within animals.
- **Mandatory**: Present both the animal-level paired analysis ($\text{df} = 29$) and the Nadeau-Bengio repeated-CV analysis ($\text{df} = 19$) side-by-side. 
- **Guideline**: Do not portray either method as "proving the other wrong"; rather, explain that the Nadeau-Bengio test confirms **algorithmic consistency across splits**, while the animal-level paired test reflects **statistical generalisability across the underlying biological population of rats**.

---

## 3. Policy on Model Status: Primary Benchmark vs. Sensitivity Analyses

### Primary Outcome ($\Delta\text{VO}_{2\text{max}}$)
- **Primary Benchmark**: **Baseline M1 (Ridge $\alpha = 1.0$)**
  - Features: Training Group (Control, 4w, 8w), Biological Sex, and Pre-Exercise Baseline $\text{VO}_{2\text{max}}$.
  - Performance: $\text{RMSE} = 4.480 \pm 0.130$ mL/kg/min, $R^2 = 0.688 \pm 0.018$.
- **Sensitivity Analysis**: **Tuned Ridge ($\alpha = 0.1$)**
  - Performance: $\text{RMSE} = 4.335 \pm 0.203$ mL/kg/min, $R^2 = 0.708 \pm 0.028$.
  - Narrative Rule: State clearly that relaxing regularization slightly reduces shrinkage bias towards OLS, but the $+0.020$ difference in $R^2$ is not statistically significant at the animal level ($p = 0.599$). Do not claim that $0.708$ represents a newly validated performance breakthrough.

### Secondary Outcome ($\Delta\%\text{ Body Fat}$)
- **Primary Benchmark**: **Baseline M1 (Ridge $\alpha = 1.0$)**
  - Features: Training Group, Biological Sex, and Pre-Exercise Baseline Body Fat %.
  - Performance: $\text{RMSE} = 1.667 \pm 0.037\%$, $R^2 = 0.639 \pm 0.016$.
- **Exploratory Model**: **Interaction Ridge (`FE5`, $\alpha = 0.5$)**
  - Features: M1 + Training Group $\times$ Sex interaction terms.
  - Performance: $\text{RMSE} = 1.525 \pm 0.027\%$, $R^2 = 0.698 \pm 0.011$.
  - Narrative Rule: Explicitly identify the interaction model as **exploratory and hypothesis-generating**, discovered post hoc during screening. State that while the interaction term $\gamma_{8w}$ is nominally significant in OLS ($p = 0.031$), it does not achieve statistical significance under family-wise error rate control ($p_{\text{adj}} > 0.05$) or animal-level paired error reduction ($p = 0.161$).

---

## 4. Policy on Measurement Noise Floor Claims

### Historical Context
Stage 7.1 suggested that an expected 5–8% treadmill test-retest CV mathematically establishes an empirical prediction error floor of $\sim 4.3$ mL/kg/min for $\Delta\text{VO}_{2\text{max}}$, rendering $R^2 \ge 0.80$ impossible.

### Corrected Policy
1. Replicate technical test-retest measurements were not conducted within the MoTrPAC rat cohort.
2. Therefore, an empirical noise floor **cannot be directly estimated from this dataset**.
3. All text claiming that $R^2 \ge 0.80$ is "mathematically impossible" or "biologically unattainable" is completely removed.
4. Replace with:
   > *"Replicate test-retest measurements were not available in this cohort; therefore, an empirical measurement-error floor could not be estimated. The evaluated models did not achieve out-of-fold $R^2 \ge 0.80$, reflecting the constraints of cohort size ($N = 30$) and individual biological response variation."*

---

## 5. Policy on Transcriptomic Utility vs. Biological Relevance

### Mandatory Distinction
1. **Predictive Utility**: Emphasize the central negative finding: high-dimensional multi-tissue transcriptomics (skeletal muscle and adipose) failed to provide incremental out-of-sample predictive value over simple phenotypic variables in this small cohort ($N = 30$, $N_{\text{train}} = 24$). This failure is driven by $p \gg N$ variance inflation.
2. **Biological Relevance**: Clearly state that this does **not** imply transcriptomics is biologically uninformative. Consortial studies confirm extensive exercise-induced transcriptomic remodeling; however, terminal post-intervention profiles do not serve as prospective baseline prognostic biomarkers of individual trainability.
