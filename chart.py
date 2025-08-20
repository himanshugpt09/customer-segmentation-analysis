"""
chart.py
Generates a professional Seaborn boxplot of purchase amount distribution by customer segment.

Author / Verification: 24f1002302@ds.study.iitm.ac.in
"""

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# -------------------------------
# Step 1: Generate synthetic data
# -------------------------------
np.random.seed(42)

segments = ["High Value", "Medium Value", "Low Value", "Occasional"]
data = []

# Simulate different spending distributions per segment
for seg in segments:
    if seg == "High Value":
        spend = np.random.normal(loc=500, scale=80, size=200)
    elif seg == "Medium Value":
        spend = np.random.normal(loc=300, scale=60, size=200)
    elif seg == "Low Value":
        spend = np.random.normal(loc=150, scale=40, size=200)
    else:  # Occasional
        spend = np.random.normal(loc=80, scale=30, size=200)
    
    for val in spend:
        data.append({"Segment": seg, "PurchaseAmount": max(val, 5)})

df = pd.DataFrame(data)

# -------------------------------
# Step 2: Seaborn styling
# -------------------------------
sns.set_style("whitegrid")
sns.set_context("talk")
palette = sns.color_palette("Set2")

# -------------------------------
# Step 3: Create boxplot
# -------------------------------
fig = plt.figure(figsize=(8, 8), dpi=64)  # 8in * 64dpi = 512px
ax = sns.boxplot(x="Segment", y="PurchaseAmount", data=df, palette=palette)

plt.title("Purchase Amount Distribution by Customer Segment", fontsize=16, weight="bold")
plt.xlabel("Customer Segment")
plt.ylabel("Purchase Amount (USD)")
plt.xticks(rotation=15)

# -------------------------------
# Step 4: Save output (EXACT 512x512)
# -------------------------------
fig.set_size_inches(8, 8)  # enforce exact size
plt.savefig("chart.png", dpi=64)  # no bbox_inches="tight"
print("Chart saved as chart.png (exactly 512x512 px)")
