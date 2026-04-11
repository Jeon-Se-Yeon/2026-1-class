import numpy as np

a = np.array(
    [
        [0, 1, 2, 3, 4],
        [5, 6, 7, 8, 9]
    ]
)

print(a)

b = np.array(
    [
        [1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1],
    ]
)

print(b)

# Write your code here.
result = np.vstack([a, b])
print(result)