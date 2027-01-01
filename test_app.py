cat << 'EOF' > test_app.py
from app import app

def test_login_page_loads():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Login Demo" in response.data

def test_valid_login():
    client = app.test_client()
    response = client.post("/", data={"username": "admin", "password": "secret123"})
    assert response.status_code == 200
    assert b"Welcome, admin!" in response.data

def test_invalid_login():
    client = app.test_client()
    response = client.post("/", data={"username": "admin", "password": "wrong"})
    assert response.status_code == 401
    assert b"Invalid credentials" in response.data
EOF
