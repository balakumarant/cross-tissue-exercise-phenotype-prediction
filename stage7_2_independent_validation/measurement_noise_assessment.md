# Stage 7.2 Independent Audit of Measurement Noise & Prediction Error Floor Claims

## 1. Audit Context & Prior Claims

In Stage 7.1, it was argued that:
> *"The aspirational threshold of $R^2 \ge 0.80$ cannot be achieved because the baseline model RMSE ($4.34$ mL/kg/min) is already approaching an irreducible measurement noise floor derived from an expected $5–8\%$ treadmill test-retest coefficient of variation."*

This independent audit investigates:
1. The empirical source and mathematical validity of this claim within the MoTrPAC rat dataset.
2. Whether technical test-retest repeatability data exist in the cohort to establish a rigorous error floor for the derived change score ($\Delta\text{VO}_{2\text{max}}$).

---

## 2. Empirical Data Inspection

An exhaustive search of all raw and processed MoTrPAC metadata files (`metadata/`, `data/raw/`, `data/processed/phenotype_validated.csv`) revealed:
- Each animal in the 30-rat analysis cohort underwent exactly **one** graded treadmill maximal oxygen consumption test at baseline (`vo2_max_baseline`) and **one** terminal graded treadmill test post-intervention (`vo2_max_post_training`).
- **No duplicate or repeated technical measurements were collected** for the same animal within the same experimental time window (e.g., back-to-back testing within 24–48 hours).
- Therefore, **the MoTrPAC study design does not contain internal repeatability data**.

---

## 3. Mathematical Propagation of Measurement Noise

If we examine how a hypothetical technical measurement error in single-point maximal oxygen consumption propagates to the change score $\Delta\text{VO}_{2\text{max}} = \text{VO}_{2\text{max, post}} - \text{VO}_{2\text{max, pre}}$, the variance of the difference is:
$$\text{Var}(\Delta Y) = \text{Var}(Y_{\text{post}}) + \text{Var}(Y_{\text{pre}}) - 2 \text{Cov}(Y_{\text{pre}}, Y_{\text{post}})$$

Assuming the true underlying physiological state is subject to independent additive measurement noise $\epsilon_{\text{pre}} \sim \mathcal{N}(0, \sigma_{\epsilon}^2)$ and $\epsilon_{\text{post}} \sim \mathcal{N}(0, \sigma_{\epsilon}^2)$:
$$\text{Var}(\epsilon_{\Delta}) = \sigma_{\epsilon}^2 + \sigma_{\epsilon}^2 = 2 \sigma_{\epsilon}^2 \implies \text{SD}(\epsilon_{\Delta}) = \sqrt{2} \cdot \sigma_{\epsilon}$$

- The cohort mean baseline $\text{VO}_{2\text{max}}$ is $68.54$ mL/kg/min.
- If external literature estimates of a $5–8\%$ coefficient of variation (CV) for rodent open-circuit indirect calorimetry (e.g., Bedford et al., Wisloff et al.) are applied:
  - At $\text{CV} = 5\%$: $\sigma_{\epsilon} \approx 0.05 \times 68.54 = 3.43$ mL/kg/min $\implies \text{SD}(\epsilon_{\Delta}) = \sqrt{2} \times 3.43 \approx 4.85$ mL/kg/min.
  - At $\text{CV} = 8\%$: $\sigma_{\epsilon} \approx 0.08 \times 68.54 = 5.48$ mL/kg/min $\implies \text{SD}(\epsilon_{\Delta}) = \sqrt{2} \times 5.48 \approx 7.75$ mL/kg/min.

### Analytical Inconsistency
Notice that if the technical noise on the difference score were truly between $4.85$ and $7.75$ mL/kg/min, then an empirical out-of-fold RMSE of **$4.34$ mL/kg/min** (achieved by Tuned Ridge) would be **lower than the theoretical noise floor** at both the $5\%$ and $8\%$ levels! 

This discrepancy arises because:
1. Maximal oxygen consumption measurements are not completely independent; animal-specific behavioral familiarity and treadmill compliance induce covariance between tests.
2. The 5–8% figure cited in external literature reflects total between-day biological-plus-technical variability across different laboratory setups, not the tightly controlled consortium protocol executed by the MoTrPAC animal phenotyping site.

---

## 4. Formal Audit Verdict on Noise Floor Claims

### Mandatory Scientific Correction
1. **Unsubstantiated Mathematical Floor**:
   The claim that an exact mathematical "prediction error floor" of $\approx 4.3$ mL/kg/min is dictated by a 5–8% test-retest CV is **theoretically problematic and cannot be verified from the dataset**.
2. **Explicit Required Statement**:
   > **AUDIT FINDING**: Replicate technical test-retest treadmill measurements are unavailable in the public MoTrPAC rat endurance-training cohort. Consequently, an irreducible measurement-noise floor for $\Delta\text{VO}_{2\text{max}}$ **cannot be empirically established from this dataset**.
3. **Appropriate Framing**:
   The failure to achieve $R^2 \ge 0.80$ should be attributed strictly to **demonstrated statistical factors**:
   - Small cohort size ($N = 30$, $N_{\text{train}} = 24$, $N_{\text{test}} = 6$).
   - Large sampling variance of out-of-fold metrics ($\text{SE}_{R^2} \approx 0.03$).
   - Heterogeneity in individual exercise responsiveness and spontaneous sedentary baseline shifts.
   - External literature estimates of indirect calorimetry variability may be cited only as qualitative context regarding the inherent challenge of physiological bioenergetics testing, but must never be presented as an empirically verified cohort parameter.
