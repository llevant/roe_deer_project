# Step 2: read the counts from data/tannenberg_counts.txt, compute
# the mean with numpy and write the result into the folder results/.

import numpy as np

counts = []
with open("data/tannenberg_counts.txt") as f:
    for line in f:
        fields = line.strip().split(",")   # e.g. ["2018", "31"]
        counts.append(int(fields[1]))

mean = np.mean(counts)
print(f"Mean count: {mean:.1f} roe deer")

with open("results/mean_count.txt", "w") as f:
    f.write(f"Mean count 2018-2025: {mean:.1f} roe deer\n")

print("Saved the result in results/mean_count.txt")
