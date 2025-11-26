import pytest
from django.test import Client

@pytest.fixture
def client():
    return Client()

def test_health(client):
    res = client.get('/')
    assert res.status_code == 200
    assert res.json().get('status') == 'ok'

def test_compute_endpoint(client):
    res = client.get('/compute/?nums=1,2,3')
    assert res.status_code == 200
    data = res.json()
    assert 'result' in data
    assert data['result']['sum'] == 6.0

def test_compute_invalid(client):
    res = client.get('/compute/?nums=a,b,c')
    assert res.status_code == 400
