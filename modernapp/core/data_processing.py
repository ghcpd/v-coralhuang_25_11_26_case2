import numpy as np
import pandas as pd
from scipy import stats


def compute_stats(values):
    """
    Compute basic statistics and a simple linear trend on the provided values.

    Args:
        values (Iterable[Number]): numeric values.

    Returns:
        dict: summary statistics.
    """
    series = pd.Series(values, dtype=float)
    summary = {
        "count": int(series.count()),
        "mean": float(series.mean()) if len(series) else None,
        "median": float(series.median()) if len(series) else None,
        "std": float(series.std(ddof=1)) if len(series) > 1 else None,
        "min": float(series.min()) if len(series) else None,
        "max": float(series.max()) if len(series) else None,
    }

    if len(series) >= 2:
        x = np.arange(len(series))
        lin = stats.linregress(x, series.values)
        summary["trend_slope"] = float(lin.slope)
        summary["trend_rvalue"] = float(lin.rvalue)
    else:
        summary["trend_slope"] = None
        summary["trend_rvalue"] = None

    return summary
