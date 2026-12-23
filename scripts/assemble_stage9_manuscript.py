import os

def assemble_manuscript():
    with open('stage9_scientific_manuscript/04_title_page.md', 'r', encoding='utf-8') as f:
        title_page = f.read()
    with open('stage9_scientific_manuscript/03_abstract.md', 'r', encoding='utf-8') as f:
        abstract = f.read()
    with open('stage9_scientific_manuscript/05_methods_reproducibility.md', 'r', encoding='utf-8') as f:
        methods = f.read()
    with open('stage9_scientific_manuscript/06_results_and_statistical_reporting.md', 'r', encoding='utf-8') as f:
        results = f.read()
    with open('stage9_scientific_manuscript/07_discussion_and_limitations.md', 'r', encoding='utf-8') as f:
        discussion = f.read()
    with open('stage9_scientific_manuscript/08_figure_captions.md', 'r', encoding='utf-8') as f:
        fig_captions = f.read()
    with open('stage9_scientific_manuscript/09_table_captions.md', 'r', encoding='utf-8') as f:
        tab_captions = f.read()
    with open('stage9_scientific_manuscript/10_references.md', 'r', encoding='utf-8') as f:
        references = f.read()

    # Introduction text
    introduction = """# Introduction

Regular aerobic endurance exercise induces profound multi-organ adaptations that enhance cardiorespiratory fitness, optimize substrate metabolism, and reduce systemic adiposity, thereby exerting potent protective effects against metabolic, cardiovascular, and chronic degenerative diseases [1-5]. Cardiorespiratory fitness, objectively quantified by maximal oxygen consumption (VO2max), stands as one of the most powerful independent prognostic indicators of all-cause mortality, cardiovascular longevity, and metabolic resilience [3,4]. Concurrently, exercise-induced alterations in whole-body adiposity and fat distribution contribute significantly to improved insulin sensitivity and diminished cardiometabolic risk [5]. 

Despite the universally established health benefits of regular physical activity at the population level, individual phenotypic responses to standardized exercise training exhibit wide heterogeneity [6-9]. Classic human intervention trials, notably the landmark HERITAGE Family Study, revealed substantial inter-individual variability in VO2max trainability, spanning from negligible changes or non-response in some individuals to improvements exceeding 40% in others subjected to identical, fully supervised training regimens [6,7]. Similar heterogeneity characterizes exercise-induced body fat loss and glycemic adaptation [7,8]. 

Elucidating the molecular determinants of this response heterogeneity represents a paramount objective of precision exercise medicine [8,9]. High-throughput functional genomics—most notably bulk and single-cell RNA sequencing—has emerged as a transformative paradigm for decoding the systemic transducing mechanisms underlying physical activity [1,2,10,11]. Exercise training triggers dynamic, multi-tissue transcriptional reprogramming across primary locomotor organs and metabolic control centers [1,2]. In skeletal muscle depots, endurance training orchestrates extensive remodeling characterized by mitochondrial biogenesis, oxidative phosphorylation enzyme induction, enhanced capillary density, and fiber-type transition [1,8]. In adipose tissues, endurance exercise enhances mitochondrial respiration, stimulates white adipose browning and lipolysis, and modulates brown adipose thermogenesis and fuel utilization [1,2].

Given the systemic, multi-organ nature of exercise adaptation, high-dimensional multi-tissue transcriptomics has been widely proposed as a rich source of candidate molecular biomarkers capable of predicting individual responsiveness [1,8,9,11]. However, a critical methodological challenge in biomedical data science is distinguishing between **molecular association** and **individual-level out-of-fold predictive utility** [12-15]. In functional genomics, standard differential expression workflows test whether gene transcripts correlate with training status or group-level adaptation. Yet, establishing that hundreds or thousands of genes are statistically associated with exercise at the group level does not prove that these transcripts can improve individual-level prognostic accuracy when evaluated on unseen holdout subjects [13-15]. 

This distinction is especially acute in high-dimensional biological regimes where the number of molecular features vastly exceeds the number of available biological specimens ($p \gg N$) [14,18-20]. In such small-sample settings, complex machine learning and sparse penalization algorithms are highly prone to variance inflation, feature-selection instability, and subtle data leakage, frequently producing inflated in-sample correlations that catastrophically fail to generalize out-of-fold [14,18,20]. 

Furthermore, translational prediction models must demonstrate **incremental predictive value** beyond readily accessible, non-invasive physiological and phenotypic covariates [12,19]. In exercise physiology, standard variables—including the cumulative external exercise stimulus (training duration and intensity), biological sex, and baseline physiological capacity—account for a substantial fraction of adaptive variation [6,7]. The "law of initial values" dictates that individuals with lower baseline aerobic capacity typically experience greater relative adaptations, while highly fit individuals encounter physiological ceiling constraints [6]. Unless high-dimensional molecular assays demonstrate statistically verifiable error reduction beyond a well-calibrated physiological benchmark, their practical and translational utility remains unsubstantiated [12,19].

To address this fundamental research gap, we conducted an exploratory predictive investigation utilizing the multi-tissue transcriptomic and longitudinal physiological dataset from the Molecular Transducers of Physical Activity Consortium (MoTrPAC) adult rat cohort [1,2]. The central research question governing this study is:

> *"Do terminal post-training multi-tissue transcriptomic profiles provide additional predictive information about individual exercise adaptation beyond training group, sex, and baseline physiological measurements?"*

To answer this question rigorously, we formulated a parsimonious physiological benchmark (Model M1) utilizing training group, sex, and standardized baseline physiological states within a strict, leakage-free 20-repeat 5-fold cross-validation architecture (100 outer test folds). We then evaluated single-tissue and multi-tissue transcriptomic feature representations across four primary locomotor and metabolic depots (gastrocnemius muscle, vastus lateralis muscle, subcutaneous white adipose tissue, and brown adipose tissue). We systematically assessed out-of-fold prediction error, high-dimensional feature selection stability, and formal inferential paired comparisons, thereby providing a definitive biostatistical appraisal of the predictive capacity of terminal multi-tissue transcriptomics in exercise adaptation."""

    # Assemble full manuscript
    sections = [
        title_page,
        "\n\n---\n\n",
        abstract,
        "\n\n---\n\n",
        introduction,
        "\n\n---\n\n",
        methods,
        "\n\n---\n\n",
        results,
        "\n\n---\n\n",
        discussion,
        "\n\n---\n\n",
        references,
        "\n\n---\n\n",
        tab_captions,
        "\n\n---\n\n",
        fig_captions
    ]

    full_text = "".join(sections)
    with open('stage9_scientific_manuscript/02_full_manuscript.md', 'w', encoding='utf-8') as f:
        f.write(full_text)

    # Word count evaluation
    # Body word count (Introduction + Methods + Results + Discussion)
    body_text = introduction + "\n" + methods + "\n" + results + "\n" + discussion
    body_words = len(body_text.split())
    total_words = len(full_text.split())
    print(f'Full manuscript written successfully.')
    print(f'Body word count: {body_words:,} words (Target: 5,000–7,000 words)')
    print(f'Total manuscript word count: {total_words:,} words (including all front/back matter)')

if __name__ == '__main__':
    assemble_manuscript()
