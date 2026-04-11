import numpy as np

a = np.array([1, 2, 3])

print(a)

# Write your code here.
result = np.concatenate([np.repeat(a, 3), np.tile(a, 3)])
print(result)