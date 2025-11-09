import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# read in the data
df = pd.read_csv('vgsales.csv')
# drop rows with missing values
df.dropna(inplace=True)

# group data by game name and sum global sales
game_sales = df.groupby('Name')['Global_Sales'].sum()
# sort by global sales
game_sales = game_sales.sort_values(ascending=False)
# display top 10 games
print(game_sales.head(10))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv("sales_data1.csv")
# Check for missing data
print("Missing Data:\n", data.isna().sum())