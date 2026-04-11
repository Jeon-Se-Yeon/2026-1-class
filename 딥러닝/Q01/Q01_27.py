import numpy as np

diabetes_data = np.genfromtxt(
    "./dataset/diabetes.csv",
    delimiter=",",
    dtype=float,
    usecols=[0, 1, 2, 3, 4, 5, 6, 7, 8],
    skip_header=1
)

# Write your code here.
x = np.unique(diabetes_data[diabetes_data[:, 8] == 1, 2])[-2]
print(x)