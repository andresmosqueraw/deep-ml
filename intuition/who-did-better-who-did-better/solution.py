import numpy as np
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    mean = np.mean(class_scores)
    values = class_scores - mean
    values_squared = values ** 2
    variance = np.sum(values_squared) / len(class_scores)
    dev_std = np.sqrt(variance)
    return (score - mean) / dev_std