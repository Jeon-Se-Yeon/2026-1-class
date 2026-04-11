import numpy as np

diabetes_data = np.genfromtxt(
    "./dataset/diabetes.csv",
    delimiter=",",
    usecols=[0, 1, 2, 3, 4, 5, 6, 7],
    skip_header=1
)

print(diabetes_data)

# Write your code here.
corr_matrix = np.corrcoef(diabetes_data[:,2], diabetes_data[:, 5])
print(corr_matrix)
print(corr_matrix[0, 1])