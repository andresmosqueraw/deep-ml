
import numpy as np

def rmse(y_true, y_pred):
    # Write your code here
    if y_true.size == 0 or y_pred.size == 0:
        raise ValueError("not possible")
    if y_true.shape != y_pred.shape:
        raise ValueError("not possible")
    rmse_res = np.mean(np.square(y_true - y_pred)) ** 0.5
    return round(rmse_res,3)
