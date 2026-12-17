import numpy as np

def recall(y_true, y_pred):
    """
    Calculate the recall metric for binary classification.
    
    Args:
        y_true: Array of true binary labels (0 or 1)
        y_pred: Array of predicted binary labels (0 or 1)
    
    Returns:
        Recall value as a float
    """
    # Your code here
    n = y_true.shape[0]
    TP = np.zeros(n)
    FN = np.zeros(n)
    for i in range(n):
        if y_true[i] == 1:
            if y_pred[i] == 1:
                TP[i] = 1
            else:
                FN[i] = 1
    
    return np.sum(TP) / (np.sum(TP) + np.sum(FN))
        

