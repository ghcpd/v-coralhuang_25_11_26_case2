from data_processing import compute_values

def test_compute_values_basic():
    result = compute_values([1, 2, 3, 4])
    assert result['count'] == 4
    assert result['sum'] == 10
    assert abs(result['mean'] - 2.5) < 1e-9
    assert result['min'] == 1
    assert result['max'] == 4

def test_compute_empty():
    result = compute_values([])
    assert result == {}
