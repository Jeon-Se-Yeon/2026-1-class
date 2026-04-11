import numpy as np

x = np.arange(9).reshape(3, 3)

print(x)

# Write your code here.
result = x[:, [1,0,2]]
print(result)