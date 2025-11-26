import numpy as np
import pandas as pd

def compute_values(numbers):
    if not numbers:
        return {}
    arr = np.array(numbers)
    s = pd.Series(arr)
    return {
        'count': int(s.count()),
        'sum': float(s.sum()),
        'mean': float(s.mean()),
        'median': float(s.median()),
        'std': float(s.std()),
        'min': float(s.min()),
        'max': float(s.max()),
        'skew': float(s.skew()),
    }
