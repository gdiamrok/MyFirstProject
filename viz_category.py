import os
import pandas as pd
import matplotlib.pyplot as plt

# Paths
PROJECT = r"C:\Users\geodi\PycharmProjects\MyFirstProject"
CSV_PATH = os.path.join(PROJECT, "category_sales_profit.csv")
OUT_DIR = os.path.join(PROJECT, "images")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PNG = os.path.join(OUT_DIR, "category_sales_profit.png")

# Load data
df = pd.read_csv(CSV_PATH)
print(df)

# Plot
fig, ax1 = plt.subplots(figsize=(8,5))

bars = ax1.bar(df["category"], df["total_profit"], color="#1976d2", label="Profit")
ax1.set_xlabel("Category")
ax1.set_ylabel("Total Profit ($)")
ax1.set_title("Profit & Margin by Category")

# Add value labels
for b in bars:
    ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 1000, f"{b.get_height():,.0f}", ha="center", fontsize=8)

# Secondary y-axis for margin
ax2 = ax1.twinx()
ax2.plot(df["category"], df["avg_margin"], color="#ff9800", marker="o", linewidth=2, label="Profit Margin")
ax2.set_ylabel("Avg Profit Margin")

# Legends
ax1.legend(loc="upper left")
ax2.legend(loc="upper right")

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=150)
plt.show()

print("Saved figure ->", OUT_PNG)
