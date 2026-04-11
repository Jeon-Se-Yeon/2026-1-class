import numpy as np

iris_data = np.genfromtxt(
    "./dataset/Iris.csv",
    delimiter=",",
    skip_header=1,
    usecols=[4]
)

print(iris_data)

# Write your code here.
print(np.where(iris_data > 1.0)[0][0])