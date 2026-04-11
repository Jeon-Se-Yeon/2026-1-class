import numpy as np

a = np.arange(10)

print(a)

b = np.repeat(1, 10)

print(b)

# Write your code here.
result = np.hstack([a.reshape(2, 5), b.reshape(2, 5)])
print(result)