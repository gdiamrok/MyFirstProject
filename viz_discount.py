import os
import pandas as pd
import matplotlib.pyplot as plt

# ---- 1. Paths
PROJECT = r"C:\Users\geodi\PycharmProjects\MyFirstProject"
CSV_PATH = os.path.join(PROJECT, "discount_bucket.csv")          # αν το έσωσες αλλού, άλλαξέ το
OUT_DIR  = os.path.join(PROJECT, "images")
os.makedirs(OUT_DIR, exist_ok=True)
OUT_PNG  = os.path.join(OUT_DIR, "discount_vs_profit.png")

# ---- 2. Load
df = pd.read_csv(CSV_PATH)
# Αν οι στήλες “κολλήσουν” σε μία (π.χ. χωρίς header), δοκίμασε:
# df = pd.read_csv(CSV_PATH, names=["discount_bucket","total_profit"])

# Ταξινόμηση bucket με φυσική σειρά (0.0, 0.1, …)
order = sorted(df["discount_bucket"].astype(str).tolist(),
               key=lambda x: float(x.split(",")[0]))
df["discount_bucket"] = pd.Categorical(df["discount_bucket"].astype(str), categories=order, ordered=True)
df = df.sort_values("discount_bucket")

# ---- 3. Plot
plt.figure(figsize=(9,5))
bars = plt.bar(df["discount_bucket"].astype(str), df["total_profit"])

# Χρωμάτισε κόκκινο τα αρνητικά, πράσινο τα θετικά (προαιρετικό)
for b, v in zip(bars, df["total_profit"]):
    b.set_color("#2e7d32" if v >= 0 else "#c62828")

plt.title("Total Profit by Discount Bucket")
plt.xlabel("Discount bucket")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

# Ετικέτες πάνω από κάθε μπάρα (προαιρετικό)
for b, v in zip(bars, df["total_profit"]):
    plt.text(b.get_x() + b.get_width()/2, v + (2000 if v>=0 else -2000),
             f"{v:,.0f}", ha="center", va="bottom" if v>=0 else "top", fontsize=9)

plt.tight_layout()
plt.savefig(OUT_PNG, dpi=150, bbox_inches="tight")
plt.show()

print("Saved figure ->", OUT_PNG)
