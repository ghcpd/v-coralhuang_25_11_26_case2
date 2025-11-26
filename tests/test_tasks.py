from core.tasks import compute_summary_stats


def test_compute_summary_stats_task_eager():
    values = [2, 4, 6]
    async_result = compute_summary_stats.delay(values)
    result = async_result.get()
    assert result["mean"] == 4.0
    assert result["count"] == 3
