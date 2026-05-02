def get_auth_header(client):
    client.post(
        "/auth/register",
        json={"email": "owner@example.com", "password": "Password123"},
    )
    login = client.post(
        "/auth/token",
        data={"username": "owner@example.com", "password": "Password123"},
    )
    token = login.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_items_crud_flow(client):
    headers = get_auth_header(client)

    create_res = client.post(
        "/items",
        json={"title": "Premier item", "description": "description test"},
        headers=headers,
    )
    assert create_res.status_code == 201
    item = create_res.json()
    item_id = item["id"]

    list_res = client.get("/items", headers=headers)
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1

    get_res = client.get(f"/items/{item_id}", headers=headers)
    assert get_res.status_code == 200
    assert get_res.json()["title"] == "Premier item"

    update_res = client.put(
        f"/items/{item_id}",
        json={"title": "Item modifie"},
        headers=headers,
    )
    assert update_res.status_code == 200
    assert update_res.json()["title"] == "Item modifie"

    delete_res = client.delete(f"/items/{item_id}", headers=headers)
    assert delete_res.status_code == 204

    get_deleted = client.get(f"/items/{item_id}", headers=headers)
    assert get_deleted.status_code == 404


def test_items_requires_authentication(client):
    response = client.get("/items")
    assert response.status_code == 401
