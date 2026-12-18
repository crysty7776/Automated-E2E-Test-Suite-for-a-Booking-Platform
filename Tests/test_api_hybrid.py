import random
import pytest
from playwright.sync_api import APIRequestContext, Page, expect
from conftest import ADMIN_USERNAME, ADMIN_PASSWORD


@pytest.mark.api
def test_api_get_rooms(page: Page, base_url: str):
    """Verificare directa REST API pentru lista de camere."""
    response = page.request.get(f"{base_url}api/room")
    assert response.status == 200

    body = response.json()
    assert "rooms" in body
    assert len(body["rooms"]) > 0


@pytest.mark.regression
def test_hybrid_api_create_room_and_verify_in_ui(page: Page, base_url: str):
    """API Login (fara UI) -> API Setup -> Verificare UI -> API Teardown."""
    api: APIRequestContext = page.request

    # 1. Autentificare prin API (fara UI)
    auth_resp = api.post(
        f"{base_url}api/auth/login",
        data={"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD},
    )
    assert auth_resp.status == 200

    token_value = ""
    if auth_resp.text():
        token_value = auth_resp.json().get("token", "")
    elif "set-cookie" in auth_resp.headers:
        cookie_pair = auth_resp.headers["set-cookie"].split(";")[0]
        token_value = cookie_pair.split("=", 1)[1]

    assert token_value, "Nu s-a putut extrage token-ul de autentificare"
    auth_headers = {"Cookie": f"token={token_value}"}

    # 2. Setup: creare camera direct prin API
    room_number = str(random.randint(500, 999))
    create_resp = api.post(
        f"{base_url}api/room",
        headers=auth_headers,
        data={
            "roomName": room_number,
            "type": "Suite",
            "accessible": True,
            "image": "/images/room2.jpg",
            "description": f"Hybrid API-UI Suite {room_number}",
            "features": ["WiFi", "TV", "Safe"],
            "roomPrice": 320,
        },
    )
    assert create_resp.status in (200, 201)

    rooms_list = api.get(f"{base_url}api/room").json()["rooms"]
    created_room = next(
        (r for r in rooms_list if r["roomName"] == room_number), None
    )
    assert created_room is not None
    room_id = created_room["roomid"]

    try:
        # 3. Injectam cookie-ul in browser (bypass Login UI) si verificam in Admin UI
        page.context.add_cookies(
            [{"name": "token", "value": token_value, "url": base_url}]
        )
        page.goto(f"{base_url}admin/rooms")
        expect(page.get_by_text(room_number).first).to_be_visible()
    finally:
        # 4. Teardown: stergem camera prin API ca sa lasam mediul curat
        delete_resp = api.delete(
            f"{base_url}api/room/{room_id}",
            headers=auth_headers,
        )
        assert delete_resp.status in (200, 202, 204)