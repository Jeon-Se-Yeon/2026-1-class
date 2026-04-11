import numpy as np

x = np.arange(10)

print(x)

# Write your code here.
result = np.array([a for a in x if a % 2 == 1])
print(result)