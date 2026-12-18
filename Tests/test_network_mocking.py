import pytest
from faker import Faker
from playwright.sync_api import Page, Route, expect
from Pages.home_page import HomePage

fake = Faker()


@pytest.mark.regression
def test_mock_rooms_list_in_ui(page: Page, base_url: str):
    """Intercepteaza API-ul de camere si injecteaza o camera fictiva in UI."""
    mocked_payload = {
        "rooms": [
            {
                "roomid": 999,
                "roomName": "999",
                "type": "Suite",
                "accessible": True,
                "image": "/images/room2.jpg",
                "description": "QA Mocked Presidential Suite",
                "features": ["WiFi", "TV", "Safe"],
                "roomPrice": 999,
            }
        ]
    }

    def handle_rooms_route(route: Route):
        if route.request.resource_type in ("fetch", "xhr") and route.request.method == "GET":
            route.fulfill(status=200, json=mocked_payload)
        else:
            route.continue_()

    page.route("**/room*", handle_rooms_route)
    HomePage(page).open(base_url)

    expect(page.get_by_text("QA Mocked Presidential Suite")).to_be_visible()


@pytest.mark.regression
def test_contact_form_handles_server_500_error(page: Page, base_url: str):
    """Simuleaza o eroare 500 de backend la trimiterea formularului de contact."""
    def handle_message_error(route: Route):
        if route.request.resource_type in ("fetch", "xhr") and route.request.method == "POST":
            route.fulfill(status=500, json={"error": "Internal Server Error"})
        else:
            route.continue_()

    page.route("**/message*", handle_message_error)

    home = HomePage(page)
    home.open(base_url)
    home.submit_contact_form(
        name=fake.name(),
        email=fake.email(),
        phone=fake.numerify("07##########"),
        subject="Server error simulation",
        description="Testing UI resilience when backend returns HTTP 500.",
    )

    expect(home.success_message).not_to_be_visible()