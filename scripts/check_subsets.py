import pandas as pd
import numpy as np

for name, path in [
    ("loop6_3 (historical)", "audit/loop6_3/statistics/recomputed_cells.csv"),
    ("loop6_6 (fresh)", "audit/loop6_6/test_recompute_output/recomputed_cells.csv")
]:
    df = pd.read_csv(path)
    if "dataset" in df.columns:
        df["cohort"] = df["dataset"]
    print(f"\n==================== {name} ====================")
    
    # 3 methods: FCAG, FCM, FastMVC
    m3 = df[df["method"].isin(["FCAG", "FCM", "FastMVC"])]
    print(f"\n3 methods (FCAG, FCM, FastMVC) across all cohorts (count={len(m3)}):")
    print(f"Mean Stability: {m3['mean_stability'].mean():.6f}")
    print(f"Mean External ARI: {m3['mean_external_ari'].mean():.6f}")
    print(f"Mean Gap: {m3['mean_gap'].mean():.6f}")
    print(f"Arithmetic Gap (Stab - Acc): {m3['mean_stability'].mean() - m3['mean_external_ari'].mean():.6f}")

    # Check which cells among 3 methods are discordant
    # In Table 4 / Rule (i), discordant cohorts for FCM are 3 (CNS, Colon, Ovarian - SRBCT is degenerate so 100% degen),
    # for FCAG: CNS, Colon, Prostate (3)
    # for FastMVC: CNS, Colon, Prostate (3)
    # That is 3 + 3 + 3 = 9 cells!
    # Let's check these 9 cells:
    disc_9 = df[
        ((df["method"] == "FCM") & df["cohort"].isin(["cns", "colon", "ovarian"])) |
        ((df["method"] == "FCAG") & df["cohort"].isin(["cns", "colon", "prostate"])) |
        ((df["method"] == "FastMVC") & df["cohort"].isin(["cns", "colon", "prostate"]))
    ]
    print(f"\n9 discordant cells of FCAG, FCM, FastMVC (count={len(disc_9)}):")
    for idx, r in disc_9.iterrows():
        print(f"  {r['cohort']:<10} {r['method']:<10} stab={r['mean_stability']:.4f} acc={r['mean_external_ari']:.4f} gap={r['mean_gap']:.4f}")
    print(f"9 cells Mean Stability: {disc_9['mean_stability'].mean():.6f}")
    print(f"9 cells Mean External ARI: {disc_9['mean_external_ari'].mean():.6f}")
    print(f"9 cells Mean Gap: {disc_9['mean_gap'].mean():.6f}")
    print(f"9 cells Arithmetic Gap: {disc_9['mean_stability'].mean() - disc_9['mean_external_ari'].mean():.6f}")

    # Let's check non-degenerate cells (60 cells)
    if "passes_5pct_27of30" in df.columns:
        nondeg = df["passes_5pct_27of30"]
    else:
        nondeg = df["nondegenerate_5pct_repeats"] >= 27
    c60 = df[nondeg]
    print(f"\n60 Non-degenerate cells:")
    print(f"Mean Stability: {c60['mean_stability'].mean():.6f}")
    print(f"Mean External ARI: {c60['mean_external_ari'].mean():.6f}")
    print(f"Mean Gap: {c60['mean_gap'].mean():.6f}")
    print(f"Median Gap: {c60['mean_gap'].median():.6f}")

    # All 72 cells:
    print(f"\nAll 72 cells:")
    print(f"Mean Stability: {df['mean_stability'].mean():.6f}")
    print(f"Mean External ARI: {df['mean_external_ari'].mean():.6f}")
    print(f"Mean Gap: {df['mean_gap'].mean():.6f}")
    print(f"Median Gap: {df['mean_gap'].median():.6f}")
