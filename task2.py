import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Διαβάζουμε τα δεδομένα
df = pd.read_csv('employees_filtered_task1.csv')

# 2. Ελέγχουμε γενικά το dataset
print("\nPreview:")
print(df.head())

print("\nInfo:")
print(df.info())

print("\nStatistics:")
print(df.describe())

# 3. Έλεγχος για κενά δεδομένα
print("\nMissing values per column:")
print(df.isnull().sum())

# 4. Κατανομή μισθών
plt.figure(figsize=(8, 5))
sns.histplot(df['Salary'], bins=15, kde=True)
plt.title('Salary Distribution')
plt.xlabel('Salary')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# 5. Μέσος μισθός ανά Performance Score
plt.figure(figsize=(7, 5))
sns.barplot(x='PerfScoreID', y='Salary', data=df, hue='PerfScoreID', palette='viridis', legend=False)
plt.title('Average Salary by Performance Score')
plt.xlabel('Performance Score ID')
plt.ylabel('Average Salary')
plt.tight_layout()
plt.show()

# 6. Μέσος βαθμός ικανοποίησης ανά Τμήμα (DeptID)
plt.figure(figsize=(7, 5))
sns.barplot(x='DeptID', y='EmpSatisfaction', data=df, hue='DeptID', palette='coolwarm', legend=False)
plt.title('Employee Satisfaction by Department ID')
plt.xlabel('Department ID')
plt.ylabel('Avg Satisfaction')
plt.tight_layout()
plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1) Διαβάζουμε τα φιλτραρισμένα δεδομένα του Task 1
df = pd.read_csv('employees_filtered_task1.csv')
df = pd.read_csv('employees_filtered_task1.csv')

# --- Department mapping (για ονόματα στα charts) ---
dept_map = {
    1: 'Admin Offices',
    2: 'IT/IS',
    3: 'Production',
    4: 'Sales',
    5: 'Executive Office',
    6: 'Software Engineering',
}
if 'DeptID' in df.columns and 'Department' not in df.columns:
    df['Department'] = df['DeptID'].map(dept_map).fillna(df['DeptID'])
    group_col = 'Department'


# 2) Αν δεν υπάρχει στήλη Department, δουλεύουμε με DeptID
group_col = 'Department' if 'Department' in df.columns else 'DeptID'

# (Προαιρετικά) Αν έχεις μόνο DeptID και θέλεις ονόματα, βάλε mapping εδώ:
# dept_map = {
#     1: 'Admin Offices', 3: 'IT/IS', 4: 'Production', 5: 'Sales',
#     6: 'Executive Office', 7: 'Software Engineering'  # συμπλήρωσε ό,τι λείπει
# }
# if group_col == 'DeptID':
#     df['Department'] = df['DeptID'].map(dept_map).fillna(df['DeptID'])
#     group_col = 'Department'

# 3) Υπολογισμός μέσων όρων ανά τμήμα
agg = (df.groupby(group_col)
         .agg(avg_salary=('Salary', 'mean'),
              avg_satisfaction=('EmpSatisfaction', 'mean'))
         .reset_index())

# 4) Προαιρετική ταξινόμηση (π.χ. κατά avg_salary φθίνον)
# agg = agg.sort_values('avg_salary', ascending=False)
agg = agg.sort_values(group_col)

# 5) Διάγραμμα: bar (μισθοί) + line (ικανοποίηση) με δύο άξονες
x = np.arange(len(agg))

fig, ax1 = plt.subplots(figsize=(11, 6))

# Bar: Average Salary (μπλε, αριστερός άξονας)
bars = ax1.bar(x, agg['avg_salary'], width=0.6, label='Average Salary')
ax1.set_ylabel('Average Salary', color='tab:blue')
ax1.tick_params(axis='y', labelcolor='tab:blue')

# Line: Average Satisfaction (κόκκινο, δεξιός άξονας)
ax2 = ax1.twinx()
ax2.plot(x, agg['avg_satisfaction'], marker='o', linestyle='-', color='tab:red',
         label='Average Employee Satisfaction')
ax2.set_ylabel('Average Employee Satisfaction', color='tab:red')
ax2.tick_params(axis='y', labelcolor='tab:red')

# X labels
ax1.set_xticks(x)
ax1.set_xticklabels(agg[group_col], rotation=20, ha='right')

# Τίτλος & legend
ax1.set_title('Average Salary and Employee Satisfaction by Department')

# Συνδυασμένο legend
lines, labels = [], []
for a in (ax1, ax2):
    h, l = a.get_legend_handles_labels()
    lines += h; labels += l
ax1.legend(lines, labels, loc='upper left')

plt.tight_layout()
plt.show()
plt.tight_layout()
plt.savefig('avg_salary_vs_satisfaction_by_dept.png', dpi=150, bbox_inches='tight')
plt.show()
# Υπολογισμός συσχέτισης μεταξύ μισθού και ικανοποίησης
corr = agg['avg_salary'].corr(agg['avg_satisfaction'])
print(f'Correlation (avg salary vs avg satisfaction): {corr:.2f}')

# === TASK 3: Average Absences by Performance Score ===
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('employees_filtered_task1.csv')

# 1) Στήλη performance: κείμενο αν υπάρχει, αλλιώς mapping από ID -> όνομα
if 'PerformanceScore' in df.columns:
    perf_col = 'PerformanceScore'
else:
    perf_col = 'PerfScoreID'
    perf_map = {
        1: 'PIP',
        2: 'Needs Improvement',
        3: 'Fully Meets',
        4: 'Exceeds',
    }
    df['PerformanceScore'] = df['PerfScoreID'].map(perf_map)
    perf_col = 'PerformanceScore'

# 2) Ταξινόμηση κατηγοριών όπως στο expected output
order = ['Exceeds', 'Fully Meets', 'Needs Improvement', 'PIP']
df['PerformanceScore'] = pd.Categorical(df['PerformanceScore'],
                                        categories=order, ordered=True)

# 3) Υπολογισμός μέσων απουσιών ανά performance
agg_abs = (
    df.groupby('PerformanceScore', observed=True)['Absences']
      .mean()
      .reset_index(name='avg_absences')
)

# 4) Bar chart με viridis, χωρίς legend
plt.figure(figsize=(9, 5))
ax = sns.barplot(
    data=agg_abs,
    x='PerformanceScore', y='avg_absences',
    palette='viridis', legend=False
)

# 5) Labels / τίτλος
ax.set_title('Average Number of Absences by Performance Score')
ax.set_xlabel('Performance Score')
ax.set_ylabel('Average Number of Absences')

# (προαιρετικά) Ετικέτες πάνω στις μπάρες
for p in ax.patches:
    ax.annotate(f"{p.get_height():.1f}",
                (p.get_x() + p.get_width() / 2, p.get_height()),
                ha='center', va='bottom', fontsize=9)

plt.tight_layout()
# (προαιρετικά) αποθήκευση
plt.savefig('avg_absences_by_performance.png', dpi=150, bbox_inches='tight')
plt.show()

# (προαιρετικά) Μια απλή συσχέτιση ID vs Absences αν έχεις PerfScoreID
if 'PerfScoreID' in df.columns:
    corr = df[['PerfScoreID', 'Absences']].corr().loc['PerfScoreID', 'Absences']
    print(f"Correlation (PerfScoreID vs Absences): {corr:.2f}")

