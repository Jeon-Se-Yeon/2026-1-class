import numpy as np

np.random.seed(316)

x = np.random.randint(1, 50, 20)

print(x)

# Write your code here.
print(np.where(x < 10, 10, np.where(x > 30, 30, x)))