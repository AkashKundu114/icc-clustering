import pandas as pd
import numpy as np

fresh_df = pd.read_csv("audit/loop6_6/test_recompute_output/recomputed_cells.csv")
hist_df = pd.read_csv("audit/loop6_3/statistics/recomputed_cells.csv")

print("=== VERIFICATION OF ALL QUANTITIES ===")

# 1. 18 discordant & non-degenerate cells
both_fresh = fresh_df[fresh_df["passes_rule_i_prime_intersection"]]
both_hist = hist_df[hist_df["rule_i"] & (hist_df["nondegenerate_5pct_repeats"] >= 27)]
print(f"Fresh 18 cells count: {len(both_fresh)}")
print(f"  Mean Stab: {both_fresh['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {both_fresh['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {both_fresh['mean_gap'].mean():.6f}")
print(f"  Median Gap:{both_fresh['mean_gap'].median():.6f}")

print(f"Hist 18 cells count: {len(both_hist)}")
print(f"  Mean Stab: {both_hist['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {both_hist['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {both_hist['mean_gap'].mean():.6f}")
print(f"  Median Gap:{both_hist['mean_gap'].median():.6f}")

# 2. 72 evaluated cells unconstrained
print("\nFresh 72 cells:")
print(f"  Mean Stab: {fresh_df['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {fresh_df['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {fresh_df['mean_gap'].mean():.6f}")
print(f"  Median Gap:{fresh_df['mean_gap'].median():.6f}")
print(f"  Mean Null: {fresh_df['mean_null_stability'].mean():.6f}")

print("\nHist 72 cells:")
print(f"  Mean Stab: {hist_df['saved_mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {hist_df['saved_mean_external_ari'].mean():.6f}")
h_gap = hist_df['saved_mean_stability'] - hist_df['saved_mean_external_ari']
print(f"  Mean Gap:  {h_gap.mean():.6f}")
print(f"  Median Gap:{h_gap.median():.6f}")
print(f"  Mean Null: {hist_df['saved_mean_null_stability'].mean():.6f}")

# 3. 60 non-degenerate cells
fresh_60 = fresh_df[fresh_df["passes_5pct_27of30"]]
hist_60 = hist_df[hist_df["nondegenerate_5pct_repeats"] >= 27]
print(f"\nFresh 60 non-degenerate cells count: {len(fresh_60)}")
print(f"  Mean Stab: {fresh_60['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {fresh_60['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {fresh_60['mean_gap'].mean():.6f}")
print(f"  Median Gap:{fresh_60['mean_gap'].median():.6f}")

print(f"\nHist 60 non-degenerate cells count: {len(hist_60)}")
print(f"  Mean Stab: {hist_60['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {hist_60['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {hist_60['mean_gap'].mean():.6f}")
print(f"  Median Gap:{hist_60['mean_gap'].median():.6f}")

# 4. FCAG/FCM/FastMVC 18 cells (3 methods x 6 cohorts)
m3_fresh = fresh_df[fresh_df["method"].isin(["FCAG", "FCM", "FastMVC"])]
m3_hist = hist_df[hist_df["method"].isin(["FCAG", "FCM", "FastMVC"])]
print(f"\n3 methods x 6 cohorts (18 cells):")
print(f"  Mean Stab: {m3_fresh['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {m3_fresh['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {m3_fresh['mean_gap'].mean():.6f}")

# 5. FCAG/FCM/FastMVC 9 discordant cells (3 cohorts each)
nine_fresh = fresh_df[
    ((fresh_df["method"] == "FCM") & fresh_df["dataset"].isin(["cns", "colon", "ovarian"])) |
    ((fresh_df["method"] == "FCAG") & fresh_df["dataset"].isin(["cns", "colon", "prostate"])) |
    ((fresh_df["method"] == "FastMVC") & fresh_df["dataset"].isin(["cns", "colon", "prostate"]))
]
print(f"\n9 discordant cells of 3 methods:")
print(f"  Mean Stab: {nine_fresh['mean_stability'].mean():.6f}")
print(f"  Mean Acc:  {nine_fresh['mean_external_ari'].mean():.6f}")
print(f"  Mean Gap:  {nine_fresh['mean_gap'].mean():.6f}")
print(f"  Mean Null: {nine_fresh['mean_null_stability'].mean():.6f}")
print(f"  Stab - Null: {nine_fresh['mean_stability'].mean() - nine_fresh['mean_null_stability'].mean():.6f}")
