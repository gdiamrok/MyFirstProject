import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://storage.googleapis.com/courses_data/Assignment%20CSV/finance_liquor_sales.csv"
df = pd.read_csv(url)
print(df.shape)
print(df.head())

df.dropna(how='all', inplace=True)
df.drop_duplicates(inplace=True)

# Μετατροπή ημερομηνίας
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Κρατάμε τα έτη 2016–2019
df = df[(df['date'].dt.year >= 2016) & (df['date'].dt.year <= 2019)]

# Έλεγχος για numeric στήλες
num_cols = ['bottles_sold', 'sale_dollars']
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

popular_items = (
    df.groupby(['zip_code', 'item_number'])['bottles_sold']
    .sum()
    .reset_index()
)

# Βρες το item με τις περισσότερες πωλήσεις ανά zip
idx = popular_items.groupby('zip_code')['bottles_sold'].idxmax()
top_items = popular_items.loc[idx]
print(top_items.head())

store_sales = (
    df.groupby('store_number')['sale_dollars']
    .sum()
    .reset_index()
    .rename(columns={'sale_dollars': 'total_sales'})
)

store_sales['sales_percentage'] = (
    store_sales['total_sales'] / store_sales['total_sales'].sum() * 100
)
print(store_sales.head())

plt.figure(figsize=(10,6))
plt.scatter(top_items.index, top_items['bottles_sold'], color='royalblue')
plt.title('Bottles Sold per Zip Code (2016–2019)')
plt.xlabel('Zip Code')
plt.ylabel('Bottles Sold')
plt.grid(True)
plt.show()

sns.scatterplot(data=top_items, x='zip_code', y='bottles_sold')
plt.title('Bottles Sold per Zip Code (2016–2019)')
plt.show()

top_items.to_csv('top_items_by_zip.csv', index=False)
store_sales.to_csv('store_sales_percentage.csv', index=False)

# =============================================
#  Liquor Sales Analysis  (Final Assignment)
# =============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ----------------------------------------------------
# 1. Read Dataset
# ----------------------------------------------------
url = "https://storage.googleapis.com/courses_data/Assignment%20CSV/finance_liquor_sales.csv"
df = pd.read_csv(url)

# ----------------------------------------------------
# 2. Data Cleaning
# ----------------------------------------------------
df.dropna(how="all", inplace=True)
df.drop_duplicates(inplace=True)

# Convert date to datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Keep years 2016–2019
df = df[(df["date"].dt.year >= 2016) & (df["date"].dt.year <= 2019)]

# Convert numeric columns
num_cols = ["bottles_sold", "sale_dollars"]
for c in num_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# ----------------------------------------------------
# 3. Task 1 — Most popular item per ZIP code
# ----------------------------------------------------
popular_items = (
    df.groupby(["zip_code", "item_number"])["bottles_sold"]
    .sum()
    .reset_index()
)

idx = popular_items.groupby("zip_code")["bottles_sold"].idxmax()
top_items = popular_items.loc[idx].reset_index(drop=True)
print("Top items per ZIP code:")
print(top_items.head())

# ----------------------------------------------------
# 4. Task 2 — Sales percentage per store
# ----------------------------------------------------
store_sales = (
    df.groupby(["store_name"])["sale_dollars"]
    .sum()
    .reset_index()
    .rename(columns={"sale_dollars": "total_sales"})
)

store_sales["sales_percentage"] = (
    store_sales["total_sales"] / store_sales["total_sales"].sum() * 100
)

# Keep top 15 for visualization
top_stores = store_sales.sort_values("sales_percentage", ascending=False).head(15)
print("\nTop stores by % sales:")
print(top_stores)

# ----------------------------------------------------
# 5. Visualization — Matplotlib
# ----------------------------------------------------
plt.figure(figsize=(10, 6))
plt.barh(top_stores["store_name"], top_stores["sales_percentage"], color="skyblue")
plt.gca().invert_yaxis()

# Sales per store (2016–2019)
store_sales = (
    df.groupby('store_name', as_index=False)['sale_dollars']
      .sum()
      .rename(columns={'sale_dollars': 'total_sales'})
)

# %Sales
total = store_sales['total_sales'].sum()
store_sales['sales_percentage'] = (store_sales['total_sales'] / total) * 100

# Κράτα Top 15 και στρογγύλεψε για labels
top_stores = (store_sales
              .sort_values('sales_percentage', ascending=False)
              .head(15)
              .reset_index(drop=True))
top_stores['pct_label'] = top_stores['sales_percentage'].round(2)

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(top_stores['store_name'], top_stores['sales_percentage'], color='#5DA5DA')
ax.invert_yaxis()  # μεγαλύτερο % επάνω
ax.set_title('%Sales by store', fontsize=13)
ax.set_xlabel('%Sales')

# ίδιο “εύρος” άξονα με το παράδειγμα (~0–20)
ax.set_xlim(0, 20)

# labels στο τέλος κάθε μπάρας (π.χ. 18.9)
for i, v in enumerate(top_stores['sales_percentage']):
    ax.text(v + 0.2, i, f'{v:.2f}', va='center', fontsize=9)

plt.tight_layout()
plt.show()

import seaborn as sns
plt.figure(figsize=(10, 5))
sns.barplot(
    data=top_stores,
    x='sales_percentage', y='store_name',
    palette='Spectral'
)
plt.title('%Sales by Store', fontsize=13)
plt.xlabel('%Sales'); plt.ylabel('Store Name')
plt.xlim(0, 20)

# labels πάνω στις μπάρες
for i, (v, y) in enumerate(zip(top_stores['sales_percentage'], top_stores['store_name'])):
    plt.text(v + 0.2, i, f'{v:.2f}', va='center', fontsize=9)

plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
sns.barplot(
    data=top_stores,
    x='sales_percentage',
    y='store_name',
    hue='store_name',            # Προσθήκη για αποφυγή προειδοποίησης
    dodge=False,                 # Για να μην κάνει offset τις μπάρες
    palette='Spectral',
    legend=False                 # Κρύβει το legend
)
plt.title('%Sales by Store', fontsize=13)
plt.xlabel('%Sales')
plt.ylabel('Store Name')
plt.xlim(0, 20)

# labels πάνω στις μπάρες
for i, (v, y) in enumerate(zip(top_stores['sales_percentage'], top_stores['store_name'])):
    plt.text(v + 0.2, i, f'{v:.2f}', va='center', fontsize=9)

plt.tight_layout()
plt.show()

import plotly.express as px

fig = px.bar(
    top_stores.sort_values('sales_percentage'),  # ascending για να βγαίνει το μεγαλύτερο πάνω μετά το invert
    x='sales_percentage', y='store_name',
    color='total_sales',  # colorbar με πωλήσεις
    orientation='h',
    color_continuous_scale='plasma',
    title='%Sales by Store',
    labels={'sales_percentage': '%Sales', 'store_name': 'Store Name', 'total_sales': 'sale_dollars'}
)

# Εμφάνιση ποσοστού δεξιά από τις μπάρες
fig.update_traces(
    text=top_stores.sort_values('sales_percentage')['pct_label'].astype(str),
    texttemplate='%{text}',
    textposition='outside'
)

# ίδιο range και σειρά κατηγοριών
fig.update_layout(
    xaxis=dict(range=[0, 20]),
    yaxis={'categoryorder': 'total ascending'},
    margin=dict(l=10, r=40, t=60, b=10),
    height=600
)
fig.show()
