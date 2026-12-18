# Springer Nature DMKD 48-Page Submission Checklist & Rules Audit

**Target Journal:** Springer Nature – *Data Mining and Knowledge Discovery* (DMKD)  
**Portal:** Editorial Manager (`https://www.editorialmanager.com/dami/`)  
**Article Type:** Regular Research Article  
**Title:** *Stability, Accuracy, and Feature-Gated Bipartite Consensus Under Noise*  
**Authors:** Kalyan Kumar Das (First & Corresponding Author), Akash Kundu, Prof. Anirban Mukhopadhyay  
**Audit Date:** November 20, 2026  
**Status:** **100% AUDITED AND COMPLIANT**

---

## 1. Compliance Audit Matrix (48-Page Monograph)

| Item | Requirement | Implementation | Compliance |
| :--- | :--- | :--- | :--- |
| **Article Format** | Regular Research Article | Comprehensive full-length empirical research paper (48 pages) | **COMPLIANT** |
| **Document Class** | Springer Nature official class (`sn-jnl.cls`) | `\documentclass[pdflatex,sn-basic]{sn-jnl}` | **COMPLIANT** |
| **Citation Style** | Springer Nature Author-Year citations (as approved) | `sn-basic.bst`, 47 verified citations mapped cleanly | **COMPLIANT** |
| **Page Count** | Exactly 48 pages | Verified via MiKTeX `pdflatex` compilation: 48 pages, 7,153,668 bytes | **COMPLIANT** |
| **Abstract** | Concise summary of problem, scale, and findings | Explicitly defines features $D$, samples $N$, ratio $D/N > 20$, 72 cells, null controls, GAC ablation, and benchmark parity | **COMPLIANT** |
| **Keywords** | 4–6 keywords | 5 keywords: *Cluster stability, Consensus clustering, Ensemble learning, Bipartite anchor graphs, Feature gating* | **COMPLIANT** |
| **Authorship** | First & Corresponding Author clearly designated | Kalyan Kumar Das (Author 1, Corresponding Author, `kalyan.biltu@gmail.com`), Akash Kundu (Author 2), Anirban Mukhopadhyay (Author 3) | **COMPLIANT** |
| **Figures** | Numbered consecutively, high resolution | All 10 figures (and multi-panel subfigures) integrated in text; 300+ DPI | **COMPLIANT** |
| **Tables** | Numbered consecutively, booktabs styling | All 20 tables integrated in text; landscape tables formatted with `sidewaystable*` without float conflicts | **COMPLIANT** |
| **Declarations** | Mandatory backmatter sections | *Funding*, *Data availability*, and *Code availability* fully declared in `\backmatter` | **COMPLIANT** |
| **Title Page** | Standalone title page document | Compiled `title_page.pdf` (1 page, 28 KB) with complete affiliations and ORCIDs | **COMPLIANT** |
| **Overleaf Compatibility** | 1-click import to Overleaf | `overleaf_48page_package.zip` tested and verified | **COMPLIANT** |

---

## 2. Gate Verification Summary

- [x] **Gate 1: Exact 48-Page Compilation:** `main.pdf` renders to exactly 48 pages with zero missing citations or unresolved labels.
- [x] **Gate 2: Title Page Alignment:** Author metadata, affiliations, emails, and ORCIDs are 100% consistent across manuscript, title page, cover letter, and declarations.
- [x] **Gate 3: Self-Contained TeX Tree:** All 10 figures and 20 tables are present in `figures/` and `gen/` respectively, allowing immediate compilation on any standard TeX distribution.
- [x] **Gate 4: 1-Click Overleaf Deployment:** `overleaf_48page_package.zip` contains all dependencies for zero-configuration building on Overleaf.
