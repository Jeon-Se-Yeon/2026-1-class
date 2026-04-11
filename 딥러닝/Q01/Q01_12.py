import numpy as np

a = np.array([1, 2, 3, 4, 5])

print(a)

b = np.array([4, 5, 6, 7, 8, 9])

print(b)

# Write your code here.
result = np.setdiff1d(a,b)
print(result)