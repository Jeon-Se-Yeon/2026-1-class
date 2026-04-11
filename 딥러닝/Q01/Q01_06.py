import numpy as np

x = np.arange(10)

print(x)

# Write your code here.
y = x.copy()
y = np.where(y % 2 == 1, 0, y)
print(x,y)