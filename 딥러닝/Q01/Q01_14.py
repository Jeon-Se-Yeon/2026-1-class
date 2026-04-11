import numpy as np

a = np.array([2, 6, 1, 9, 10, 3, 27])

print(a)

# Write your code here.
result = np.extract((a >= 5) & (a <= 10), a)
print(result)