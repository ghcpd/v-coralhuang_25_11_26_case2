import numpy as np
import pandas as pd
from scipy import stats


def summarize_dataframe(df: pd.DataFrame) -> dict:
    """Return a summary of numeric columns: mean, median, std."""
    numeric = df.select_dtypes(include=[np.number])
    results = {}
    for col in numeric.columns:
        arr = numeric[col].dropna().astype(float)
        results[col] = {
            'mean': float(arr.mean()),
            'median': float(arr.median()),
            'std': float(arr.std()),
        }
    return results


def t_test_sample(a, b) -> dict:
    """Run a two-sample t-test and return p-value and t-stat."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    tstat, pvalue = stats.ttest_ind(a, b, equal_var=False)
    return {'tstat': float(tstat), 'pvalue': float(pvalue)}
