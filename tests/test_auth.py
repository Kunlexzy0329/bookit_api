
def test_register_and_login(client):
    r = client.post('/auth/register', json={'name': 'Alice', 'email': 'alice@example.com', 'password': 'password123'})
    assert r.status_code == 201
    r = client.post('/auth/login', json={'email': 'alice@example.com', 'password': 'password123'})
    assert r.status_code == 200
    j = r.json()
    assert 'access_token' in j and 'refresh_token' in j
