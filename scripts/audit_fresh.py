import pandas as pd

df = pd.read_csv("audit/loop6_6/test_recompute_output/recomputed_cells.csv")
print("Columns:", df.columns.tolist())

# Check Rule (i) and Rule (i')
rule_i = df["passes_original_numeric_rule"]
nondeg = df["passes_5pct_27of30"]
both = df["passes_rule_i_prime_intersection"]

print(f"Total cells: {len(df)}")
print(f"Passing Rule (i) [Stab >= 0.50, Acc <= 0.05]: {rule_i.sum()}")
print(f"Passing Rule (i') non-degeneracy [5% min in >= 27/30]: {nondeg.sum()}")
print(f"Passing BOTH (intersection): {both.sum()}")

sub18 = df[both]
print("\n--- 18 Discordant & Non-degenerate cells (Fresh/loop6_6) ---")
for idx, r in sub18.iterrows():
    print(f"{r['dataset']:<10} {r['method']:<12} stab={r['mean_stability']:.6f} acc={r['mean_external_ari']:.6f} gap={r['mean_gap']:.6f}")

print("\n--- 18 Cell Stats ---")
print(f"Mean Stability: {sub18['mean_stability'].mean():.6f}")
print(f"Mean External ARI: {sub18['mean_external_ari'].mean():.6f}")
print(f"Mean Gap: {sub18['mean_gap'].mean():.6f}")
print(f"Median Gap: {sub18['mean_gap'].median():.6f}")

print("\n--- All 72 Cells Stats (Fresh/loop6_6) ---")
print(f"Grand Mean Stability: {df['mean_stability'].mean():.6f}")
print(f"Mean External ARI: {df['mean_external_ari'].mean():.6f}")
print(f"Mean Gap: {df['mean_gap'].mean():.6f}")
print(f"Median Gap: {df['mean_gap'].median():.6f}")

print("\n--- Historical / Saved in same file ---")
print(f"Saved Mean Stability: {df['saved_mean_stability'].mean():.6f}")
print(f"Saved Mean External ARI: {df['saved_mean_external_ari'].mean():.6f}")
hist_gap = df['saved_mean_stability'] - df['saved_mean_external_ari']
print(f"Saved Mean Gap: {hist_gap.mean():.6f}")
print(f"Saved Median Gap: {hist_gap.median():.6f}")

fails = df[~nondeg]
print(f"\n--- 12 Failing Non-degeneracy (count={len(fails)}) ---")
for idx, r in fails.iterrows():
    print(f"{r['dataset']:<10} {r['method']:<12} nondeg_repeats_5pct={r['nondegenerate_repeats_5pct']}")
