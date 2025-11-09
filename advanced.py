import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load the dataset
sample_df = pd.read_csv('15-employee_attrition.csv')

# Select numeric columns for correlation
numeric_cols = ['Age', 'DailyRate', 'DistanceFromHome', 'MonthlyIncome', 'NumCompaniesWorked', 'PercentSalaryHike',
                'TotalWorkingYears', 'TrainingTimesLastYear', 'YearsAtCompany', 'YearsInCurrentRole',
                'YearsSinceLastPromotion', 'YearsWithCurrManager']

# Calculate the correlation matrix using numpy
correlation_matrix = np.corrcoef(sample_df[numeric_cols].dropna(), rowvar=False)

# Create a heatmap using seaborn
plt.figure(figsize=(14, 10))
sns.heatmap(correlation_matrix, annot=True, fmt=".2f", xticklabels=numeric_cols, yticklabels=numeric_cols, cmap='coolwarm')
plt.title('Correlation Matrix Heatmap of Employee Attributes')
plt.show()

plt.show()


import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Load the dataset
sample_df = pd.read_csv('15-employee_attrition.csv')

# Filter the data
filtered_df = sample_df[sample_df['JobRole'].isin(['Sales Executive', 'Research Scientist', 'Laboratory Technician']) &
                        sample_df['Department'].isin(['Sales', 'Research & Development'])]

# Group by YearsAtCompany, JobRole, and Department, and calculate the mean and std of MonthlyIncome
grouped_df = filtered_df.groupby(['YearsAtCompany', 'JobRole', 'Department']).agg({
    'MonthlyIncome': ['mean', 'std', 'count']
}).reset_index()

# Flatten the MultiIndex columns
grouped_df.columns = ['YearsAtCompany', 'JobRole', 'Department', 'MeanMonthlyIncome', 'StdMonthlyIncome', 'Count']

# Filter out groups with less than 5 employees for reliability
grouped_df = grouped_df[grouped_df['Count'] >= 5]

# Create a line plot using seaborn
plt.figure(figsize=(16, 10))
line_plot = sns.lineplot(data=grouped_df, x='YearsAtCompany', y='MeanMonthlyIncome', hue='Department', style='JobRole',
                         markers=True, dashes=False, errorbar=None)

# Add error bars manually
for job_role in grouped_df['JobRole'].unique():
    role_data = grouped_df[grouped_df['JobRole'] == job_role]
    plt.errorbar(role_data['YearsAtCompany'], role_data['MeanMonthlyIncome'], yerr=role_data['StdMonthlyIncome'], fmt='o')

# Customize the plot
plt.title('Trend of Monthly Income Over Years at Company by Job Role and Department')
plt.xlabel('Years at Company')
plt.ylabel('Average Monthly Income')
plt.legend(title='Department and Job Role', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True)
plt.show()

import pandas as pd
import numpy as np
import plotly.graph_objs as go
from hypothesis_testing import stats

# Load the dataset
sample_df = pd.read_csv('15-employee_attrition.csv')

# Filter the data to include relevant columns and remove missing values
filtered_df = sample_df[['Age', 'TotalWorkingYears', 'MonthlyIncome']].dropna()

# Perform multiple linear regression using scipy
X = filtered_df[['Age', 'TotalWorkingYears']]
y = filtered_df['MonthlyIncome']

# Add a constant column for the intercept
X = np.column_stack((np.ones(X.shape[0]), X))
beta, residuals, rank, s = np.linalg.lstsq(X, y, rcond=None)

# Define the regression plane
def regression_plane(x, y, beta):
    return beta[0] + beta[1] * x + beta[2] * y

# Generate a grid of values
x_range = np.linspace(X[:, 1].min(), X[:, 1].max(), num=50)
y_range = np.linspace(X[:, 2].min(), X[:, 2].max(), num=50)
x_grid, y_grid = np.meshgrid(x_range, y_range)
z_grid = regression_plane(x_grid, y_grid, beta)

# Create a 3D scatter plot using plotly
scatter = go.Scatter3d(
    x=filtered_df['Age'],
    y=filtered_df['TotalWorkingYears'],
    z=filtered_df['MonthlyIncome'],
    mode='markers',
    marker=dict(
        size=5,
        color=filtered_df['MonthlyIncome'],
        colorscale='Bluered',
        opacity=0.8
    )
)

# Create the regression plane
plane = go.Surface(
    x=x_grid,
    y=y_grid,
    z=z_grid,
    colorscale='Blues',
    opacity=0.5
)

# Define the layout of the plot
layout = go.Layout(
    title='3D Scatter Plot of Monthly Income with Regression Plane',
    scene=dict(
        xaxis_title='Age',
        yaxis_title='Total Working Years',
        zaxis_title='Monthly Income'
    )
)

# Combine the scatter plot and plane into a figure
fig = go.Figure(data=[scatter, plane], layout=layout)

# Show the plot
fig.show()