def test_register_and_login(client):
    register_response = client.post(
        "/auth/register",
        json={"email": "alice@example.com", "password": "Password123"},
    )
    assert register_response.status_code == 201
    body = register_response.json()
    assert body["email"] == "alice@example.com"

    login_response = client.post(
        "/auth/token",
        data={"username": "alice@example.com", "password": "Password123"},
    )
    assert login_response.status_code == 200
    token_body = login_response.json()
    assert "access_token" in token_body
    assert token_body["token_type"] == "bearer"


def test_register_duplicate_email(client):
    payload = {"email": "bob@example.com", "password": "Password123"}
    first = client.post("/auth/register", json=payload)
    second = client.post("/auth/register", json=payload)

    assert first.status_code == 201
    assert second.status_code == 400
    assert second.json()["detail"] == "Email already registered"
