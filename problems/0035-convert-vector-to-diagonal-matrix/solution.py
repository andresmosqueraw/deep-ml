import numpy as np

def make_diagonal(x):
    # Your code here
    answer = np.zeros((len(x), len(x)))
    for i, v in enumerate(x):
        answer[i,i] = v
    return answer