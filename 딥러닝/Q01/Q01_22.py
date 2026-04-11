import numpy as np

iris_data = np.genfromtxt(
    "./dataset/Iris.csv",
    delimiter=",",
    skip_header=1,
    usecols=[1]
)

# Write your code here.
print(f"Mean of Iris sepal length: {np.mean(iris_data):.4f}")
print(f"Median of Iris sepal length: {np.median(iris_data)}")
print(f"Standard deviation of Iris sepal length: {np.std(iris_data):.4f}")