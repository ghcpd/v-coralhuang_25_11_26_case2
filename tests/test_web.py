import json
import pytest


def test_ping(client):
    r = client.get('/ping/')
    assert r.status_code == 200
    data = json.loads(r.content)
    assert data['ok'] is True


def test_process_endpoint(client):
    r = client.get('/process/')
    assert r.status_code == 200
    data = json.loads(r.content)
    assert 'stats' in data
    assert data['stats']['len'] == 3
    # Celery task returns squares [1,4,9]
    assert data['task_result'] == [1, 4, 9]
