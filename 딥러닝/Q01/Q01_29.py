import numpy as np

iris_data = np.genfromtxt(
    "./dataset/Iris.csv",
    delimiter=",",
    skip_header=1,
    usecols=[1, 2, 3, 4, 5]
)

# Write your code here.
values, counts = np.unique(iris_data[:, 2], return_counts = True)
print(values[np.argmax(counts)])