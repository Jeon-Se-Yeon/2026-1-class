import numpy as np

iris_data = np.genfromtxt(
    "./dataset/Iris.csv",
    delimiter=",",
    skip_header=1,
    usecols=[1]
)

print(iris_data)

print(iris_data.shape)

# Write your code here.
x = np.array([float((i - np.min(iris_data)) / (np.max(iris_data) - np.min(iris_data))) for i in iris_data])
print(x)