# Comparative Journal Submission Strategy

**Project:** Multi-Tissue Transcriptomic Associations with Exercise Adaptation (MoTrPAC Rat Cohort)  
**Evaluator:** Senior Journal Submission Specialist & Computational Biology Editor  
**Date:** October 2026 (Stage 6 Submission Package)

---

## 1. Executive Summary

This document provides a systematic, multi-dimensional comparative analysis of the four target peer-reviewed journals evaluated for manuscript submission:
1. ***PLOS Computational Biology*** (Public Library of Science)
2. ***Bioinformatics*** (Oxford University Press)
3. ***Physiological Genomics*** (American Physiological Society)
4. ***Journal of Applied Physiology*** (American Physiological Society)

Each venue is appraised across scope alignment, openness to negative/cautionary findings, methodological expectations, formatting standards, open-access policies, and anticipated review challenges.

---

## 2. Comprehensive Comparison Matrix

| Evaluation Dimension | *PLOS Computational Biology* | *Bioinformatics* | *Physiological Genomics* | *Journal of Applied Physiology* |
|---|---|---|---|---|
| **Publisher** | Public Library of Science (PLOS) | Oxford University Press (OUP) | American Physiological Society (APS) | American Physiological Society (APS) |
| **Article Type** | **Research Article** | **Original Paper** | **Research Article** | **Research Article** |
| **Primary Audience** | Computational biologists, biostatisticians, bioinformaticians. | Bioinformaticians, algorithm developers, data scientists. | Systems physiologists, functional genomics researchers. | Exercise physiologists, applied sports scientists, clinicians. |
| **Core Scope Alignment** | **Outstanding.** Focuses on biological insight derived from computational and statistical rigor. | **High.** Emphasizes algorithmic validation, reproducibility, and software tools. | **High.** Focuses on genome-wide and multi-omic mechanisms of physiological function. | **High.** The premier home for cardiorespiratory fitness ($\text{VO}_{2\text{max}}$) and exercise training. |
| **Receptivity to Negative Findings** | **Very High.** Explicit editorial policy welcoming rigorous negative/cautionary results that refute false paradigms. | **Moderate-to-High.** Receptive if presented as a methodological benchmark against HDLSS overfitting. | **Moderate.** Prefers functional mechanistic depth, but open to consortium data evaluations. | **Moderate.** Receptive if framed as testing limits of molecular trainability biomarkers. |
| **Methodological Scrutiny** | High focus on leak-free cross-validation, DOME compliance, and statistical dependencies. | Extreme focus on mathematical correctness, resampling tests, and code availability. | Moderate focus on ML; high focus on physiological plausibility and sample QC. | Extreme scrutiny on exercise protocols, $\text{VO}_{2\text{max}}$ plateau criteria, and body composition. |
| **Open Data & Code Mandate** | **Strict Mandatory Open Access.** Data and code must be publicly archived without embargo. | **Mandatory Code Availability.** Open-source repository with full reproduction instructions. | **Mandatory Data Sharing.** Must adhere to APS data availability guidelines. | **Mandatory Data Sharing.** Raw individual data points must be deposited or graphed. |
| **Word & Figure Limits** | Flexible length (~5,000–7,500 words); no rigid figure ceiling. | Strict limits for Original Papers (~7 pages, ~4,000–5,000 words, 5–7 display items). | Flexible length (~4,500–6,000 words); up to 8 figures/tables. | Flexible length (~5,000–6,500 words); structured abstract $\le 250$ words. |
| **Access Model & APC** | Full Open Access; APC $\approx \$3,100$ USD (waivers available). | Hybrid / Open Access option; APC $\approx \$3,600$ USD (standard hybrid charges apply). | Hybrid / Open Access option; APS member discounts available. | Hybrid / Open Access option; standard APS author fees apply. |

---

## 3. Detailed Venue Profiles & Editorial Fit Analysis

### 1. *PLOS Computational Biology* (Recommended Primary Target)
- **Why It Fits:** *PLOS Computational Biology* is widely regarded as the gold standard for computational biology manuscripts that deliver rigorous methodological warnings. The journal's criteria explicitly emphasize that studies providing clear, reproducible evidence against widely held assumptions (e.g., that adding omics features routinely improves prediction) are of equal or greater value than positive claims.
- **Key Editorial Advantages:**
  - Complete alignment with the DOME recommendations (*PLOS* was an early adopter).
  - High appreciation for the Nadeau-Bengio corrected resampled $t$-test and conditional permutation proofs.
  - Transparent open-science infrastructure perfectly matching the MoTrPAC data ethos.
- **Anticipated Reviewer Questions:** Reviewers will examine whether the code runs smoothly from the provided repository and whether the mathematical justification for pooled $R^2_{\text{pool}}$ is fully explained.
- **Submission Readiness:** **Fully Prepared.** Manuscript length, abstract structure, and citation format meet all *PLOS* author guidelines.

### 2. *Bioinformatics* (Recommended Tier 2 Target)
- **Why It Fits:** *Bioinformatics* is the premier technical venue for computational biology software and statistical methodologies. The paper's mathematical deconstruction of the estimation variance penalty ($+1.708 \, \text{mL} \cdot \text{kg}^{-1} \cdot \text{min}^{-1}$) and feature selection instability (Jaccard $= 0.177$) will resonate strongly with reviewers.
- **Key Considerations:** *Bioinformatics* imposes strict page formatting limits in their two-column template. The current manuscript (5,786 words) would need moderate trimming or movement of secondary outcome discussions into Supplementary Material to comply with the standard 7-page Original Paper ceiling.
- **Submission Readiness:** **Ready with Minor Text Condensation.**

### 3. *Physiological Genomics* (Recommended Tier 3 Target)
- **Why It Fits:** An official journal of the American Physiological Society, *Physiological Genomics* bridges molecular biology with intact organismal physiology. It has published numerous flagship papers analyzing rodent exercise models and multi-tissue transcriptomics.
- **Key Considerations:** Reviewers in this venue will be biologists first. They will spend less time evaluating cross-validation mathematics and more time evaluating the biological roles of gastrocnemius (`SKMGN`) vs. vastus lateralis (`SKMVL`), and subcutaneous white (`WATSC`) vs. brown (`BAT`) adipose tissue.
- **Submission Readiness:** **Fully Prepared.**

### 4. *Journal of Applied Physiology* (Recommended Alternative Physiology Target)
- **Why It Fits:** *J Appl Physiol* is the historical home of the HERITAGE Family Study and landmark papers on $\text{VO}_{2\text{max}}$ trainability (Bouchard, Rankinen, Timmons).
- **Key Considerations:** Exercise physiologists at *J Appl Physiol* will closely scrutinize the physiological testing protocols (Columbus CLAMS indirect calorimetry, EchoMRI QMR). The authors' explicit emphasis on the terminal sampling limitation is essential here to satisfy reviewers who might otherwise expect pre-training biopsies.
- **Submission Readiness:** **Fully Prepared.**

---

## 4. Sequential Submission Strategy

```mermaid
flowchart TD
    Start[Final Supervisor Review & Approval] --> Target1[Primary Submission: PLOS Computational Biology]
    Target1 -- Favorable Review --> Accept1[Publication in PLOS Computational Biology]
    Target1 -- Reviewer Pushback on Scope --> Target2[Secondary Submission: Bioinformatics]
    Target2 -- Favorable Review --> Accept2[Publication in Bioinformatics]
    Target2 -- If Methodological Ceiling Exceeded --> Target3[Tertiary Submission: Physiological Genomics]
    Target3 --> Accept3[Publication in Physiological Genomics]
```

1. **Step 1:** Submit to ***PLOS Computational Biology*** as the primary target. The manuscript is tailored to its scope, format, and philosophical commitment to rigorous negative results.
2. **Step 2:** If editorial scope triage occurs, immediately transition to ***Bioinformatics*** (condensing methods to fit the 7-page template) or ***Physiological Genomics***.
