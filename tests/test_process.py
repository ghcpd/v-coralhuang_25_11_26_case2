import pandas as pd
from src.process import summarize_dataframe, t_test_sample


def test_summarize_dataframe():
    df = pd.DataFrame({'a': [1,2,3,4], 'b': [2,2,2,2]})
    out = summarize_dataframe(df)
    assert 'a' in out and 'b' in out
    assert round(out['a']['mean'], 6) == 2.5


def test_t_test_sample_significant():
    a = [1,1,1,1,1]
    b = [5,5,5,5,5]
    res = t_test_sample(a,b)
    assert 'tstat' in res and 'pvalue' in res
    assert res['pvalue'] < 0.05
