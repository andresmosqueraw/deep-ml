import numpy as np

def linspace(start, stop, n: int) -> np.ndarray:
    """n evenly spaced values from start to stop inclusive."""
    # Your code here
    if n == 1:
        return [start]

    step = (stop - start) / (n-1)
    answer = np.zeros(n) + start
    for i in range(1, n):
        answer[i] = answer[i-1] + step
    
    return answer