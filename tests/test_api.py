from django.test import Client


def test_ping_endpoint():
    client = Client()
    resp = client.get('/api/ping/')
    assert resp.status_code == 200
    assert resp.json() == {'status': 'ok', 'message': 'pong'}
