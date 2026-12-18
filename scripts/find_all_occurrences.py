import re

targets = ['0.593', '0.485', '0.464', '0.457', '0.715', '0.716', '0.638', '0.046', '0.684', '-0.003', '0.719', '0.004', '0.510', '0.053', '0.442', '0.517', '0.052', '0.448']

with open('paper/manuscript/main.tex', 'r', encoding='utf-8') as f:
    lines = f.readlines()

occurrences = []
for i, line in enumerate(lines, 1):
    matched = [t for t in targets if t in line]
    if matched:
        occurrences.append((i, matched, line.strip()))

print(f"Total lines with matches: {len(occurrences)}")
for i, matched, line in occurrences:
    print(f"\n--- Line {i} [Matches: {matched}] ---")
    print(line)
