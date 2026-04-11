# Write your solution below.
import numpy as np

output = np.array([3.18, 6.10, 2.52])

def softmax(list):
    exp_list = np.exp(list)
    sum_exp_list = np.sum(exp_list)
    return exp_list / sum_exp_list

output = softmax(output)
print(output)