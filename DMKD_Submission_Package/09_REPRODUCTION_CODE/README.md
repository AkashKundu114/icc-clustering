# Zero-Network Arithmetic Recomputation & Reproducibility Suite

**Manuscript Title:** *Stability Without Validity: An Empirical Audit of High-Dimensional Consensus Clustering in Biomedical Cohorts* / *Stability, Accuracy, and Feature-Gated Bipartite Consensus Under Noise*  
**Authors:** Akash Kundu (First & Corresponding Author), Kalyan Kumar Das, Prof. Anirban Mukhopadhyay  
**License:** MIT License  
**GitHub Repository:** `https://github.com/AkashKundu114/clustering-stability-discordance`  
**Zenodo DOI Archive:** `https://doi.org/10.5281/zenodo.23891237`  

---

## 1. Quick Recomputation Instructions (< 50 Seconds)

Reviewers and readers can independently reproduce and audit all empirical metrics, summary tables, and statistical tests reported throughout the paper:

### A. Comprehensive Stability & Concordance Recomputation
```bash
python recompute_saved_stability.py --evidence-root "path/to/evidence/root"
```
* **Audit Scope:** Evaluates all 4,320 partition `.npy` files, 2,160 external ARI measurements, 31,320 real pairwise ARI pairs, and 31,320 null pairwise ARI pairs across 72 experimental cells (6 cohorts × 12 algorithms × 30 bootstrap resamples × 2 test splits).
* **Environment Resilience:** Contains a pure-NumPy contingency matrix fallback for `adjusted_rand_score`, enabling complete verification under enterprise environments with Windows Application Control (WDAC) or environments without compiled Cython libraries.
* **Accuracy:** Recomputed metrics match historical records to double-precision machine epsilon ($< 10^{-15}$).

### B. Benchmark Rank Differences & Friedman Non-Parametric Test
```bash
python recompute_benchmark_scores.py
```
* **Audit Scope:** Evaluates 3,000 assembled score records from 1,430 planned fits.
* **Key Findings:** Computes algorithm mean ranks and executes the Friedman non-parametric test ($\chi_F^2 = 11.56$, $\text{df} = 11$, $p = 0.40$), confirming that omnibus rank differences are statistically undetectable.

---

## 2. Package Contents
* `recompute_saved_stability.py`: Standalone double-precision recomputation script.
* `recompute_benchmark_scores.py`: Standalone benchmark matrix and Friedman test evaluator.
* `.zenodo.json`: Official Zenodo deposit metadata (creators, affiliations, ORCIDs, and abstract).
* `CITATION.cff`: Citation File Format (CFF) specification for academic attribution.
