import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    answer = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i <= j:
                answer[i][j] = 1
    return answer