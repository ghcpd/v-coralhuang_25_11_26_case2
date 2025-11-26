try:
    import pandas as pd
except Exception:  # pandas might not be installable in minimal CI
    pd = None

try:
    import numpy as np
except Exception:
    np = None

try:
    from scipy import stats
except Exception:
    stats = None
import statistics


def summarize_table(df) -> dict:
    """Return simple summary stats for numeric columns.

    This is tolerant to missing pandas/numpy by accepting either a
    pandas.DataFrame or a plain mapping of column -> list.
    """
    # if pandas present and a DataFrame, use it
    if pd is not None and hasattr(df, 'select_dtypes'):
        numeric = df.select_dtypes(include=[np.number]) if np is not None else df
        return {
            'count': int(numeric.shape[0]),
            'columns': list(numeric.columns),
            'mean': numeric.mean(axis=0).to_dict(),
            'median': numeric.median(axis=0).to_dict(),
        }

    # fallback: assume df is a dict-like mapping of column -> iterable
    if isinstance(df, dict):
        numeric_cols = {k: [v for v in col if isinstance(v, (int, float))] for k, col in df.items()}
        cols = [k for k, v in numeric_cols.items() if v]
        means = {k: (sum(v) / len(v) if len(v) else None) for k, v in numeric_cols.items() if v}
        medians = {k: (statistics.median(v) if v else None) for k, v in numeric_cols.items() if v}
        count_val = len(next(iter(numeric_cols.values()))) if numeric_cols else 0
        return {
            'count': count_val,
            'len': count_val,
            'columns': cols,
            'mean': means,
            'median': medians,
        }

    # Last resort: return empty summary
    return {'count': 0, 'columns': [], 'mean': {}, 'median': {}}


def zscore_column(series):
    # Accept either pandas Series or plain iterable
    values = None
    if pd is not None and hasattr(series, 'fillna'):
        values = series.fillna(0).tolist()
    else:
        values = [0 if v is None else v for v in list(series)]

    if stats is not None:
        return stats.zscore(values)

    # fallback pure python
    mu = statistics.mean(values) if values else 0
    stdev = statistics.pstdev(values) if values else 0
    if stdev == 0:
        return [0 for _ in values]
    return [((v - mu) / stdev) for v in values]
