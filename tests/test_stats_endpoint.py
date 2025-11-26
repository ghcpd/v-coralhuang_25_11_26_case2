import json
import math


def test_stats_endpoint(client):
    payload = {"values": [1, 2, 3, 4, 5]}
    resp = client.post("/stats", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 200
    data = json.loads(resp.content)
    assert data["status"] == "ok"
    results = data["results"]
    assert results["count"] == 5
    assert math.isclose(results["mean"], 3.0)
    assert math.isclose(results["median"], 3.0)
    assert math.isclose(results["std"], 1.5811, rel_tol=1e-3)
