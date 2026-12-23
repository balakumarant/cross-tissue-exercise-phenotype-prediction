# Stage 7.2 Statistical Uncertainty, Degrees of Freedom & Generalisation Report

## 1. The Pseudo-Replication Fallacy in Repeated Cross-Validation

A pervasive error in machine learning literature is treating individual cross-validation test folds from repeated runs as independent observations.

In a 20-repeat 5-fold cross-validation scheme ($100$ total test folds on $N = 30$ animals):
- Each animal appears in the test partition exactly 20 times.
- Within any single repeat $r$, the 5 test partitions are strictly non-overlapping, but across repeats $r_1$ and $r_2$, training and test sets overlap by approximately $80\%$.
- Consequently, test errors across folds are **positively correlated**.
- Calculating a two-sample or paired $t$-test using $N_{\text{folds}} = 100$ assumes $99$ independent degrees of freedom, which artificially deflates the standard error by a factor of:
  $$\sqrt{\frac{100}{30}} \approx 1.83$$
  This dramatically inflates Type I error rates, frequently declaring random partitioning fluctuations as "statistically significant" ($p < 0.05$).

---

## 2. Rigorous Paired Statistical Error Testing

To account for clustering, Stage 7.2 evaluates prediction error differences using two valid approaches:
1. **Animal-Level Aggregation ($N = 30$, $\text{df} = 29$)**:
   For each unique animal $i$, compute its consensus squared error and absolute error across all 20 repeats under both models, then perform a paired one-sample $t$-test and a non-parametric Wilcoxon signed-rank test on:
   $$d_i = \text{Error}_{i, \text{M1}} - \text{Error}_{i, \text{Candidate}}$$
2. **Nadeau-Bengio Corrected Repeated CV $t$-Test**:
   Adjusts the sample variance of the $R = 20$ repeat differences to account for the overlapping training-to-test ratio:
   $$\sigma_{\text{NB}} = \sqrt{\left( \frac{1}{R \cdot K} + \frac{n_{\text{test}}}{n_{\text{train}}} \right) S^2} = \sqrt{\left( \frac{1}{100} + \frac{6}{24} \right) S^2} = \sqrt{0.26 \cdot S^2}$$
   $$t_{\text{NB}} = \frac{\bar{d}}{\sigma_{\text{NB}}}, \quad \text{with } \text{df} = R - 1 = 19$$

---

## 3. Detailed Results by Physiological Outcome

### Primary Outcome: $\Delta\text{VO}_{2\text{max}}$ (Optimised Ridge $\alpha = 0.1$ vs. Baseline M1 $\alpha = 1.0$)
- **Repeat-Level Summary**:
  - Baseline M1: $\text{RMSE} = 4.4805 \pm 0.1302$ mL/kg/min, $R^2 = 0.6882 \pm 0.0182$.
  - Tuned Ridge: $\text{RMSE} = 4.3347 \pm 0.2030$ mL/kg/min, $R^2 = 0.7078 \pm 0.0282$.
  - Mean repeat-level difference: $\Delta\text{RMSE} = -0.1458 \pm 0.1353$ mL/kg/min, $\Delta R^2 = +0.0196 \pm 0.0188$.
  - Tuned Ridge achieved a lower RMSE in $18$ out of $20$ repeats ($90\%$).

- **Animal-Level Statistical Inference ($N = 30$, $\text{df} = 29$)**:
  | Error Metric | Mean Paired Reduction ($\bar{d}$) | Standard Error (SEM) | 95% Confidence Interval | $t$-statistic | Exact $p$-value | Wilcoxon $p$-value |
  | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | **Squared Error (MSE)** | $+1.2610$ | $2.3712$ | $[-3.5886, +6.1107]$ | $t = 0.5318$ | **$p = 0.5989$** | **$p = 0.6702$** |
  | **Absolute Error (MAE)** | $+0.0890$ | $0.2611$ | $[-0.4450, +0.6231]$ | $t = 0.3410$ | **$p = 0.7355$** | **$p = 0.5561$** |

- **Nadeau-Bengio Corrected CV $t$-Test**:
  - $t_{\text{NB}} = -2.1128$, $\text{df} = 19$, **$p = 0.0481$**.
- **Audit Interpretation**:
  - While the Nadeau-Bengio test across the 20 split seeds is nominally significant ($p = 0.048$), the **animal-level paired test is definitively non-significant ($p = 0.599$)**.
  - The 95% confidence interval for individual animal squared error reduction spans from $-3.59$ to $+6.11$ (centered near zero).
  - **Conclusion**: The $+0.020$ gain in $R^2$ represents a mild reduction in shrinkage bias towards OLS, but is **statistically indistinguishable from sampling noise** across the 30 animals.

---

### Secondary Outcome: $\Delta\%\text{ Body Fat}$ (Interaction Ridge `FE5` $\alpha = 0.5$ vs. Baseline M1 $\alpha = 1.0$)
- **Repeat-Level Summary**:
  - Baseline M1: $\text{RMSE} = 1.6668 \pm 0.0372\%$, $R^2 = 0.6393 \pm 0.0161$.
  - Interaction Model (`FE5`): $\text{RMSE} = 1.5252 \pm 0.0267\%$, $R^2 = 0.6980 \pm 0.0106$.
  - Mean repeat-level difference: $\Delta\text{RMSE} = -0.1417 \pm 0.0288\%$, $\Delta R^2 = +0.0588 \pm 0.0125$.
  - Interaction model achieved a lower RMSE in **$20$ out of $20$ repeats ($100\%$)**.

- **Animal-Level Statistical Inference ($N = 30$, $\text{df} = 29$)**:
  | Error Metric | Mean Paired Reduction ($\bar{d}$) | Standard Error (SEM) | 95% Confidence Interval | $t$-statistic | Exact $p$-value | Wilcoxon $p$-value |
  | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | **Squared Error (MSE)** | $+0.4529$ | $0.3150$ | $[-0.1913, +1.0970]$ | $t = 1.4377$ | **$p = 0.1612$** | **$p = 0.1909$** |
  | **Absolute Error (MAE)** | $+0.1242$ | $0.0996$ | $[-0.0796, +0.3280]$ | $t = 1.2463$ | **$p = 0.2226$** | **$p = 0.1909$** |

- **Nadeau-Bengio Corrected CV $t$-Test**:
  - $t_{\text{NB}} = -9.6604$, $\text{df} = 19$, **$p < 0.0001$**.
- **Audit Interpretation**:
  - The split-level consistency is exceptionally high ($p < 0.0001$ across repeats).
  - However, across individual animals, the error variance reduction is modest relative to between-animal heterogeneity ($p = 0.161$).
  - **Conclusion**: The interaction model represents a promising exploratory refinement that consistently fits the data better across CV partitions, but does not achieve formal statistical significance at the individual animal unit level.

---

## 4. Summary Matrix of Statistical Claims

| Outcome | Claimed Improvement | Repeat-Level Consistency | Corrected CV Test ($p$-value) | Animal-Level Paired Test ($p$-value) | Final Statistical Status |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **$\Delta\text{VO}_{2\text{max}}$** | $\Delta R^2 = +0.020$<br>$\Delta\text{RMSE} = -0.146$ | 18 / 20 repeats ($90\%$) | $p = 0.0481$ | **$p = 0.5989$** | **Not Statistically Significant** (Sampling Variation) |
| **$\Delta\%\text{ Body Fat}$** | $\Delta R^2 = +0.059$<br>$\Delta\text{RMSE} = -0.142$ | 20 / 20 repeats ($100\%$) | $p < 0.0001$ | **$p = 0.1612$** | **Exploratory Association** (Post Hoc Refinement) |
| **Transcriptomics** | Added Prognostic Value | 0 / 10 models improved | N/A (Degraded) | N/A (Degraded) | **Definitively Disproven** ($p \gg N$ Variance Inflation) |
