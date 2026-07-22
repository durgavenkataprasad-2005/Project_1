from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health():
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json()['status'] == 'ok'

def test_feedback():
    response = client.post('/api/interviews/feedback', json={'category': 'Technical', 'answer': 'I would start by defining the requirements and measuring the trade-offs clearly.'})
    assert response.status_code == 200
    assert response.json()['score'] > 0
