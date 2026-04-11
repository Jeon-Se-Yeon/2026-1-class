import numpy as np

x = np.arange(10)

print(x)

# Write your code here.
x = np.where(x % 2 == 0, 0, x)
print(x)