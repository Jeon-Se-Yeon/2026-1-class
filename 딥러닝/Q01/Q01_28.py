import numpy as np

diabetes_data = np.genfromtxt(
    "./dataset/diabetes.csv",
    delimiter=",",
    dtype=float,
    usecols=[0, 1, 2, 3, 4, 5, 6, 7, 8],
    skip_header=1
)

print(diabetes_data)

# Write your code here.
x = diabetes_data[diabetes_data[:, 1].argsort(np.set_printoptions(suppress=True, precision=4))]
print(x)