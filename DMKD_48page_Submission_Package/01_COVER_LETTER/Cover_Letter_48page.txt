# Cover Letter for Springer Nature Data Mining and Knowledge Discovery (DMKD)

**Date:** November 19, 2026  
**To:**  
The Editors-in-Chief  
*Data Mining and Knowledge Discovery* (DMKD)  
Springer Nature  

**Subject:** Submission of Regular Research Article (Full 48-Page Comprehensive Study): *"Stability, Accuracy, and Feature-Gated Bipartite Consensus Under Noise"*

Dear Editors-in-Chief and Editorial Board Members,

We are pleased to submit our original research manuscript entitled **"Stability, Accuracy, and Feature-Gated Bipartite Consensus Under Noise"** for consideration as a regular research article in *Data Mining and Knowledge Discovery* (DMKD).

### Context and Research Contribution
In high-dimensional unsupervised learning and computational oncology, resampling stability—the agreement of clustering partitions across perturbed subsamples—is routinely treated as primary empirical evidence that an identified cluster structure is reliable and biologically meaningful.

Our paper conducts an exhaustive empirical audit of the fundamental question: **Does subsample stability imply external reference-label validity when features vastly outnumber observations ($D \gg N$)?**

Evaluating six clinical benchmark cancer cohorts ($D/N > 20$, spanning 72 experimental cells, 62,640 pairwise evaluations across real and column-permuted null modes, and 2,160 external ARI measurements), our investigation reveals that **resampling stability and external reference validity are fundamentally distinct properties**:
1. Base clustering algorithms repeatedly converge onto mutually agreeing, data-driven noise partitions that exhibit zero or near-zero correspondence with clinical ground truth.
2. Across all 72 evaluated method–cohort cells, unconstrained fresh grand mean stability is $0.510$ while external accuracy collapses to $0.053$ (unconditional mean discordance gap $+0.457$, median $+0.442$).
3. Under an exploratory non-degeneracy screen (Rule i'), 18 cells exhibit severe discordance ($\text{Stab} \ge 0.50, \text{Acc} \le 0.05$), yielding a descriptive subset stability of $0.719$ against external accuracy of $0.004$ (mean gap $+0.715$).
4. Three comparative methods (FCAG, FCM, FastMVC) exhibit persistent discordance across three cohorts each (mean stability $0.684$, accuracy $-0.003$).
5. Column-permuted null controls establish that observed stability ($\approx 0.007$ under null) is authentic sample-space concentration rather than random noise; geometric projections on Prostate demonstrate that these reproducible clusters reflect continuous technical confounders (library sequencing depth and the first principal component) rather than pathology.

### Full Comprehensive Monograph Structure (48 Pages)
This comprehensive monograph provides complete mathematical foundations, algorithmic scaling proofs, inductive out-of-sample projections, multi-domain benchmark suites, and exhaustive ablation profiles integrated seamlessly into a unified narrative:
- **All 10 Publication Figures and 20 Publication Tables** are fully integrated within the body text in strict numerical sequence.
- **Asymptotic & Empirical Scaling:** Bipartite anchor graph compression reduces consensus memory from $O(N^2)$ to $O(NL)$ (a $99.6\%$ memory reduction at $N = 10^4$), scaling to $N = 10^6$ on commodity workstation hardware.
- **Factorial Ablations:** Bimodality-gated subspace selection (BGSS) is dissected alongside random subspace projections and uniform landmark selection, revealing that marginal gating provides selective gains on multimodal distributions (Leukemia $+0.398$, SRBCT $+0.447$) while failing on diffuse manifolds (Prostate, CNS).
- **Parity Across 13 Benchmarks:** Across 3,000 assembled historical score records from 1,430 planned fits, Friedman non-parametric testing ($\chi_F^2 = 11.56, p = 0.40$) proves that complex consensus mechanisms yield no omnibus advantage over single-restart K-Means.

### Reproducibility and Data Governance
In accordance with DMKD's research data policies, our complete software implementation is open-source under the MIT License (`https://github.com/AkashKundu114/clustering-stability-discordance`). To balance scientific reproducibility with patient data ethics and third-party institutional copyrights (e.g., Yale CVC terms prohibiting redistribution of Face Database B), we have instituted a **Tiered Governance Framework**:
- All open-access benchmarks (CC BY 4.0) are automatedly fetchable via canonical DOIs.
- All 4,320 evaluation partition arrays and run metadata logs are packaged confidentially for editorial and peer-review access under a Data Use Agreement.
- A zero-network Tier 1 reproduction script is provided, allowing referees to independently verify all reported summary metrics and cell-level statistics in under 50 seconds on a standard laptop workstation.

This manuscript is original work, has not been published previously, and is not currently under consideration for publication elsewhere. All authors have read and approved the submitted version.

Thank you for your consideration. We look forward to your editorial assessment and constructive peer review.

Sincerely,

**Kalyan Kumar Das** (First & Corresponding Author)  
Department of Computer Science and Engineering, Techno India University  
Sector V, Kolkata, West Bengal, India  
Email: `kalyan.biltu@gmail.com`  
ORCID: `https://orcid.org/0009-0004-8333-8900`  

**Akash Kundu**  
Department of Computer Science and Engineering, Techno India University  
Sector V, Kolkata, West Bengal, India  
Email: `akashkundu1152@gmail.com`  
ORCID: `https://orcid.org/0009-0003-8246-7316`  

**Prof. Anirban Mukhopadhyay**  
Department of Computer Science and Engineering, University of Kalyani  
Kalyani, Nadia, West Bengal, India  
Email: `anirban@klyuniv.ac.in`  
ORCID: `https://orcid.org/0000-0001-8128-3521`
