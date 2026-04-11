import numpy as np

iris_data = np.genfromtxt(
    "./dataset/Iris.csv",
    delimiter=",",
    skip_header=1,
    usecols=[1, 2, 3, 4]
)

# Write your code here.
x = iris_data[(iris_data[:, 0] < 5.0) & (iris_data[:, 2] > 1.6)]
print(x)