import numpy as np

np.random.seed(316)

a = np.random.uniform(1, 50, 20)

print(a)

print(a.shape)

# Write your code here.
top_5_indices = np.argpartition(a, -5)[-5:]
print(top_5_indices)