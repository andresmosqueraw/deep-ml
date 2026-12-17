import numpy as np
def estimate(match, quotes, k):
    # match: how well this house fits each appraiser's area (a numpy array, adding up to 1)
    # quotes: the price each appraiser would give, in $k (a numpy array)
    # k: how many appraisers the budget lets you call
    # return the firm's price for the house, in $k
    idx = np.argsort(match)[::-1]
    k_matches = match[idx][:k]
    k_quotes = quotes[idx][:k]
    new_k_matches = k_matches / np.sum(k_matches)
    weight_sum = np.sum(new_k_matches * k_quotes)

    return weight_sum
