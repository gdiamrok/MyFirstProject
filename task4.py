# === TASK 4: Department Distribution and Salary Insights ===
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1) Φόρτωση δεδομένων
df = pd.read_csv('employees_filtered_task1.csv')

# 2) Κατανομή υπαλλήλων ανά τμήμα
dept_counts = df['Department'].value_counts()

# 3) Περιγραφικά στατιστικά για μισθούς ανά τμήμα
salary_stats = (
    df.groupby('Department')['Salary']
      .describe()  # count, mean, std, min, 25%, 50%, 75%, max
      .round(2)
)
print("\n=== Salary Statistics by Department ===")
print(salary_stats)

# 4) Pie chart για την κατανομή υπαλλήλων
plt.figure(figsize=(8, 8))
colors = sns.color_palette('viridis', len(dept_counts))
plt.pie(
    dept_counts,
    labels=dept_counts.index,
    autopct='%1.1f%%',
    startangle=90,
    colors=colors
)
plt.title('Employee Distribution by Department')
plt.tight_layout()

# 5) Αποθήκευση εικόνας
plt.savefig('employee_distribution_by_department.png', dpi=150, bbox_inches='tight')
plt.show()
