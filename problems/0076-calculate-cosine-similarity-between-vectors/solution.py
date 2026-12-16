import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    if len(v1) != len(v2):
        return -1
    dot = np.dot(v1, v2)
    l2_norm_a = np.sqrt(np.sum(v1**2))
    l2_norm_b = np.sqrt(np.sum(v2**2))
    return dot / (l2_norm_a*l2_norm_b)