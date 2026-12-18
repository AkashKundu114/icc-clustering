import json
import pandas as pd
import numpy as np

df = pd.read_csv("audit/loop6_3/statistics/recomputed_cells.csv")
print("Total rows:", len(df))

# Check Rule (i): mean_stability >= 0.50 and mean_external_ari <= 0.05
rule_i = (df["mean_stability"] >= 0.50) & (df["mean_external_ari"] <= 0.05)
print("Rule (i) count:", rule_i.sum())

# Check Non-degenerate: nondegenerate_5pct_repeats >= 27
nondeg = df["nondegenerate_5pct_repeats"] >= 27
print("Non-degenerate (Rule i' non-degeneracy filter) count:", nondeg.sum())
print("Degenerate count:", (~nondeg).sum())

# Both Rule (i) AND Non-degenerate:
both = rule_i & nondeg
print("Both Rule (i) AND Non-degenerate count:", both.sum())

print("\n--- 12 Degenerate cells ---")
for idx, r in df[~nondeg].iterrows():
    print(f"{r['cohort']:<10} {r['method']:<12} repeats={r['nondegenerate_5pct_repeats']}/30  rule_i={rule_i[idx]}")

print("\n--- 20 Rule (i) cells ---")
for idx, r in df[rule_i].iterrows():
    print(f"{r['cohort']:<10} {r['method']:<12} stab={r['mean_stability']:.6f} acc={r['mean_external_ari']:.6f} gap={r['mean_gap']:.6f} nondeg={r['nondegenerate_5pct_repeats']}/30  pass_both={both[idx]}")

print("\n--- 18 Both Rule (i) AND Non-degenerate cells ---")
for idx, r in df[both].iterrows():
    print(f"{r['cohort']:<10} {r['method']:<12} stab={r['mean_stability']:.6f} acc={r['mean_external_ari']:.6f} gap={r['mean_gap']:.6f}")

print("\n--- Summary Statistics across 18 Discordant & Non-degenerate cells ---")
sub18 = df[both]
print(f"Count: {len(sub18)}")
print(f"Mean Stability: {sub18['mean_stability'].mean():.6f}")
print(f"Mean External ARI: {sub18['mean_external_ari'].mean():.6f}")
print(f"Mean Gap: {sub18['mean_gap'].mean():.6f}")
print(f"Median Gap: {sub18['mean_gap'].median():.6f}")

print("\n--- Summary Statistics across all 72 Evaluated Cells (Fresh) ---")
print(f"Grand Mean Stability: {df['mean_stability'].mean():.6f}")
print(f"Mean External ARI: {df['mean_external_ari'].mean():.6f}")
print(f"Mean Gap: {df['mean_gap'].mean():.6f}")
print(f"Median Gap: {df['mean_gap'].median():.6f}")

print("\n--- Summary Statistics across all 72 Evaluated Cells (Historical / Saved) ---")
print(f"Historical Grand Mean Stability: {df['saved_mean_stability'].mean():.6f}")
print(f"Historical Mean External ARI: {df['saved_mean_external_ari'].mean():.6f}")
hist_gap = df['saved_mean_stability'] - df['saved_mean_external_ari']
print(f"Historical Mean Gap: {hist_gap.mean():.6f}")
print(f"Historical Median Gap: {hist_gap.median():.6f}")

print("\n--- Summary Statistics across 60 Non-degenerate cells ---")
sub60 = df[nondeg]
print(f"Count: {len(sub60)}")
print(f"Mean Stability: {sub60['mean_stability'].mean():.6f}")
print(f"Mean External ARI: {sub60['mean_external_ari'].mean():.6f}")
print(f"Mean Gap: {sub60['mean_gap'].mean():.6f}")
print(f"Median Gap: {sub60['mean_gap'].median():.6f}")
