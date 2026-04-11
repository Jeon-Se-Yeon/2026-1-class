import numpy as np

wine_data = np.genfromtxt(
    "./dataset/winequality-red-v2.csv",
    delimiter=",",
    skip_header=1
)

print(wine_data.shape)

# Write your code here.
# 1. Find the number of missing values.
print(wine_data[np.isnan(wine_data)].shape[0])
# 2. Find the number of rows with at least one NaN.
print(np.array([i for i in wine_data if np.isnan(i).any()]).shape[0])