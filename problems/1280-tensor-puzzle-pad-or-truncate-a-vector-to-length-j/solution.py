import numpy as np

def pad_to(a: np.ndarray, j: int) -> np.ndarray:
    """Pad a with zeros (or truncate) to length j."""
    # Your code here
    out = np.zeros(j)
    limit = min(j, len(a))
    out[:limit] = a[:limit]
    return out