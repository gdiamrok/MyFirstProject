import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Paths
PROJECT = r"C:\Users\geodi\PycharmProjects\MyFirstProject"
CSV_PATH = os.path.join(PROJECT, "region_sales_profit.csv")
OUT_DIR = os.path.join(PROJECT, "images")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PNG = os.path.join(OUT_DIR, "region_sales_profit.png")

# Load data
df = pd.read_csv(CSV_PATH)
print(df)

# Plot
x = np.arange(len(df["region"]))
width = 0.35

plt.figure(figsize=(8,5))
bars1 = plt.bar(x - width/2, df["total_sales"], width, label="Sales", color="#1976d2")
bars2 = plt.bar(x + width/2, df["total_profit"], width, label="Profit", color="#2e7d32")

plt.title("Total Sales & Profit by Region")
plt.xlabel("Region")
plt.ylabel("Amount ($)")
plt.xticks(x, df["region"])
plt.legend()

# Add value labels
for b in bars1:
    plt.text(b.get_x() + b.get_width()/2, b.get_height() + 2000, f"{b.get_height():,.0f}", ha="center", fontsize=8)
for b in bars2:
    plt.text(b.get_x() + b.get_width()/2, b.get_height() + 2000, f"{b.get_height():,.0f}", ha="center", fontsize=8)

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=150)
plt.show()

print("Saved figure ->", OUT_PNG)
