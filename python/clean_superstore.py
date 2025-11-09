# python/clean_superstore.py

import os
import numpy as np
import pandas as pd

# --------------------------
# 1) Paths & basic settings
# --------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # φάκελος project
RAW_PATH = os.path.join(BASE_DIR, "data_raw", "SampleSuperstore.csv")
CLEAN_PATH = os.path.join(BASE_DIR, "data_clean", "superstore_clean.csv")

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

print("Reading CSV from:", RAW_PATH)

# ΣΗΜΕΙΩΣΗ: Στον ελληνικό υπολογιστή, το Excel συχνά ανοίγει CSV με όλα σε μία στήλη,
# αλλά η pandas διαβάζει κανονικά με delimiter=','.
df = pd.read_csv(
    RAW_PATH,
    sep=",",
    encoding="utf-8",
    low_memory=False,
    dtype={"Postal Code": "string"}  # Ταχυδρομικός κώδικας ως string
)

print("\n--- Preview (top 5) ---")
print(df.head())
print("\nShape:", df.shape)
print("\nDtypes:")
print(df.dtypes)

# ---------------------------------------------
# 2) Καθάρισμα ονομάτων στηλών (snake_case)
# ---------------------------------------------
def to_snake(s: str) -> str:
    return (
        s.strip()
         .replace(" ", "_")
         .replace("-", "_")
         .replace("/", "_")
         .replace("__", "_")
         .lower()
    )

df.rename(columns={c: to_snake(c) for c in df.columns}, inplace=True)

print("\nColumns after rename ->")
print(list(df.columns))

# -------------------------------------------------
# 3) Τύποι δεδομένων: μετατροπές/έλεγχοι
# -------------------------------------------------
# Αναμένουμε αυτά τα βασικά πεδία:
# ['ship_mode','segment','country','city','state','postal_code','region',
#  'category','sub_category','sales','quantity','discount','profit']

# Τύποι για numeric
num_cols = ["sales", "quantity", "discount", "profit"]
for c in num_cols:
    if c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")

# Πλήθος null μετά τη μετατροπή
print("\nNulls per column (after type coercion):")
print(df.isna().sum())

# -------------------------------------------
# 4) Trim/κανονικοποίηση κειμενικών πεδίων
# -------------------------------------------
text_cols = [
    "ship_mode","segment","country","city","state","region","category","sub_category"
]
for c in text_cols:
    if c in df.columns:
        df[c] = df[c].astype("string").str.strip()

# -------------------------------------------
# 5) Αφαίρεση Διπλοεγγραφών
# -------------------------------------------
dups = df.duplicated().sum()
print(f"\nDuplicate rows found: {dups}")
if dups > 0:
    df = df.drop_duplicates()
    print("Duplicates dropped. New shape:", df.shape)

# ----------------------------------------------------------
# 6) Βασικοί έλεγχοι εγκυρότητας / outliers flags (όχι drop)
# ----------------------------------------------------------
# Discount λογικά μεταξύ 0 και 1 (το Superstore dataset το ακολουθεί)
if "discount" in df.columns:
    invalid_discounts = df.query("discount < 0 or discount > 1").shape[0]
    print(f"\nInvalid discounts (<0 or >1): {invalid_discounts}")

# Quantity πρέπει να είναι μη αρνητικό ακέραιο
if "quantity" in df.columns:
    neg_qty = df.query("quantity < 0").shape[0]
    print(f"Negative quantities: {neg_qty}")
    # Αν θες να “διορθώσεις” αρνητικά, σχολίασε/άνοιξε την επόμενη γραμμή:
    # df.loc[df["quantity"] < 0, "quantity"] = np.nan

# Προσοχή: το profit μπορεί να είναι αρνητικό (ζημιά), οπότε δεν το πειράζουμε.

# ----------------------------------------------------------
# 7) Feature engineering: profit_margin
# ----------------------------------------------------------
if {"profit","sales"}.issubset(df.columns):
    df["profit_margin"] = np.where(df["sales"] > 0, df["profit"] / df["sales"], np.nan)

# ----------------------------------------------------------
# 8) Τελικός έλεγχος ελλείψεων / ενημέρωση
# ----------------------------------------------------------
print("\nFinal nulls per column:")
print(df.isna().sum())

print("\nDescriptive stats (numeric):")
print(df[num_cols + (["profit_margin"] if "profit_margin" in df.columns else [])].describe().T)

# ----------------------------------------------------------
# 9) Αποθήκευση cleaned αρχείου
# ----------------------------------------------------------
os.makedirs(os.path.dirname(CLEAN_PATH), exist_ok=True)
df.to_csv(CLEAN_PATH, index=False, encoding="utf-8")
print("\nSaved CLEAN file ->", CLEAN_PATH)
