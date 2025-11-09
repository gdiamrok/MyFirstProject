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
ax = sns.barplot(
    data=agg_abs,
    x='PerformanceScore', y='avg_absences',
    palette='viridis', hue='PerformanceScore', legend=False
)
