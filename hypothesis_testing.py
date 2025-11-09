import numpy as np
import matplotlib.pyplot as plt

np.random.seed(0)
days  = np.arange(1, 201)
sales = np.random.poisson(lam=2, size=200)

plt.figure(figsize=(14, 7))
markerline, stemlines, baseline = plt.stem(days, sales)  # χωρίς use_line_collection
plt.xlabel('Days')
plt.ylabel('Sales')
plt.title('Number of Items Sold over 200 Days')
plt.grid(True)
plt.show()
