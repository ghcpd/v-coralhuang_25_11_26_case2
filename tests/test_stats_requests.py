import requests


def test_health_with_requests(live_server):
    url = f"{live_server.url}/health"
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    assert data["status"] == "ok"


def test_stats_with_requests(live_server):
    url = f"{live_server.url}/stats"
    payload = {"values": [10, 20, 30]}
    resp = requests.post(url, json=payload)
    resp.raise_for_status()
    data = resp.json()
    assert data["status"] == "ok"
    results = data["results"]
    assert results["count"] == 3
    assert results["mean"] == 20.0
