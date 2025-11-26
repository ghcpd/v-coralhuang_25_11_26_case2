from data.processor import summarize_table, zscore_column
import statistics


def test_summarize_table_basic():
    # support both pandas.DataFrame and plain dict input via our tolerant function
    df = {'x': [1, 2, 3], 'y': [3, 4, 5], 'z': ['a', 'b', 'c']}
    s = summarize_table(df)
    assert s['count'] == 3
    assert 'x' in s['columns'] and 'y' in s['columns']
    assert 'mean' in s and abs(float(s['mean']['x']) - 2.0) < 1e-8


def test_zscore_column():
    seq = [1.0, 2.0, 3.0, 4.0]
    z = zscore_column(seq)
    # result could be numpy array/list depending on environment
    zvals = list(z) if not hasattr(z, 'mean') else list(z)
    mean_z = statistics.mean(zvals)
    std_z = statistics.pstdev(zvals)
    assert abs(mean_z) < 1e-8
    assert abs(std_z - 1) < 1e-8
