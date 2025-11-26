from core.data_processing import compute_stats
import math

def test_compute_stats_basic():
    stats = compute_stats([1, 2, 3, 4])
    assert stats["count"] == 4
    assert math.isclose(stats["mean"], 2.5)
    assert math.isclose(stats["median"], 2.5)
    assert math.isclose(stats["std"], 1.29099, rel_tol=1e-4)


def test_compute_stats_trend():
    stats = compute_stats([1, 2, 3])
    assert stats["trend_slope"] is not None
    assert stats["trend_rvalue"] is not None
