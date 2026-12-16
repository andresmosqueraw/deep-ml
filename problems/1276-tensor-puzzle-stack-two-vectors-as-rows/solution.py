import numpy as np

def vstack(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Stack 1-D arrays a and b as rows of a (2, n) matrix."""
    # Your code here
    answer = np.zeros((2, len(a)))
    answer[0] = a
    answer[1] = b
    return answer