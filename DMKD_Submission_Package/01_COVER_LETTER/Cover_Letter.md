# Cover Letter for Springer Nature Data Mining and Knowledge Discovery (DMKD)

**Date:** November 19, 2026  
**To:**  
The Editors-in-Chief  
*Data Mining and Knowledge Discovery* (DMKD)  
Springer Nature  

**Subject:** Submission of Regular Research Article: *"Stability Without Validity: An Empirical Audit of High-Dimensional Consensus Clustering in Biomedical Cohorts"*

Dear Editors-in-Chief and Editorial Board Members,

We are pleased to submit our original research manuscript entitled **"Stability Without Validity: An Empirical Audit of High-Dimensional Consensus Clustering in Biomedical Cohorts"** for consideration as a regular research paper in *Data Mining and Knowledge Discovery* (DMKD).

### Scientific Context & Core Findings
In high-dimensional unsupervised learning and computational oncology, resampling stability—the agreement of clustering partitions across perturbed subsamples—is routinely treated as primary empirical evidence that an identified cluster structure is reliable and biologically meaningful.

Our paper conducts an exhaustive empirical audit of the fundamental question: **Does subsample stability imply external reference-label validity when features vastly outnumber observations ($D \gg N$)?**

Evaluating six clinical benchmark cancer cohorts ($D/N > 20$, spanning 72 experimental cells, 62,640 pairwise evaluations across real and column-permuted null modes, and 2,160 external ARI measurements), our investigation reveals that **resampling stability and external reference validity are fundamentally distinct properties**:
1. Base clustering algorithms repeatedly converge onto mutually agreeing, data-driven noise partitions that exhibit zero or near-zero correspondence with clinical ground truth.
2. Across all 72 evaluated method–cohort cells, unconstrained fresh grand mean stability is $0.510$ while external accuracy collapses to $0.053$ (unconditional mean discordance gap $+0.457$, median $+0.442$).
3. Under an exploratory non-degeneracy screen (Rule i'), 18 cells exhibit severe discordance ($\text{Stab} \ge 0.50, \text{Acc} \le 0.05$), yielding a descriptive subset stability of $0.719$ against external accuracy of $0.004$ (mean gap $+0.715$).
4. Three comparative methods (FCAG, FCM, FastMVC) exhibit persistent discordance across three cohorts each (mean stability $0.684$, accuracy $-0.003$).
5. Column-permuted null controls establish that observed stability ($\approx 0.007$ under null) is authentic sample-space concentration rather than random noise; geometric projections on Prostate demonstrate that these reproducible clusters reflect continuous technical confounders (library sequencing depth and the first principal component) rather than pathology.

### Methodological Discipline & Constructive Lessons
We maintain a strictly conservative scientific posture:
- We present this work as an empirical characterization, not a universal mathematical theorem.
- We study Gated Anchor Consensus (GAC) strictly as an **experimental attribution and ablation vehicle** to diagnose which algorithmic interventions (feature gating, subspace ensembling, anchor compression) recover signal and where they fail—**not as a clinically validated or universally superior method**.
- We report negative and boundary results: across an exploratory 13-dataset multi-domain benchmark (3,000 assembled historical score records from 1,430 planned fits), non-parametric Friedman testing ($\chi_F^2 = 11.56, p = 0.40$) demonstrates that complex consensus mechanisms provide no statistically detectable edge over single-restart K-Means.
- Marginal bimodality screening (BGSS) provides cohort-specific gains on multimodal cohorts (Leukemia, SRBCT) but fails on diffuse manifolds (Prostate, CNS) and does not survive multiplicity correction (Holm-adjusted $p = 0.093$).
- We translate these findings into three operational safeguards: always benchmark stability against column-permuted nulls and partition-balance checks; audit unsupervised groupings against continuous technical covariates; and apply marginal feature filters only when coordinate distributions exhibit pronounced multimodality.

### Reproducibility and Data Governance
In accordance with DMKD's research data policies, our complete software implementation is open-source under the MIT License (`https://github.com/AkashKundu114/clustering-stability-discordance`). To balance scientific reproducibility with patient data ethics and third-party institutional copyrights (e.g., Yale CVC terms prohibiting redistribution of Face Database B), we have instituted a **Tiered Governance Framework**:
- All open-access benchmarks (CC BY 4.0) are automatedly fetchable via canonical DOIs.
- All 4,320 evaluation partition arrays and run metadata logs are packaged confidentially for editorial and peer-review access under a Data Use Agreement.
- A zero-network Tier 1 reproduction script is provided, allowing referees to independently verify all reported summary metrics and cell-level statistics in under 50 seconds on a standard laptop workstation.

This manuscript is original work, has not been published previously, and is not currently under consideration for publication elsewhere. All authors have read and approved the submitted version.

Thank you for your consideration. We look forward to your editorial assessment and constructive peer review.

Sincerely,

**Akash Kundu** (Corresponding Author)  
Department of Computer Science and Engineering, Techno India University  
Sector V, Kolkata, West Bengal, India  
Email: `akashkundu1152@gmail.com`  
ORCID: `https://orcid.org/0009-0003-8246-7316`  

**Kalyan Kumar Das**  
Department of Computer Science and Engineering, Techno India University  
Sector V, Kolkata, West Bengal, India  
Email: `kalyan.biltu@gmail.com`  
ORCID: `https://orcid.org/0009-0004-8333-8900`  

**Prof. Anirban Mukhopadhyay**  
Department of Computer Science and Engineering, University of Kalyani  
Kalyani, Nadia, West Bengal, India  
Email: `anirban@klyuniv.ac.in`  
ORCID: `https://orcid.org/0000-0001-8128-3521`
