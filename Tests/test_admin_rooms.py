import random
import pytest
from faker import Faker
from playwright.sync_api import Page, expect
from Pages.admin_rooms_page import AdminRoomsPage

fake = Faker()


@pytest.mark.smoke
def test_admin_create_room(admin_page: Page):
    rooms_page = AdminRoomsPage(admin_page)
    rooms_page.open_rooms_tab()

    room_number = str(random.randint(300, 999))
    rooms_page.create_room(
        room_name=room_number,
        room_type=random.choice(["Single", "Double", "Twin", "Family", "Suite"]),
        accessible=random.choice(["true", "false"]),
        price=str(random.randint(80, 400)),
        features=["WiFi", "TV"],
    )

    expect(admin_page.get_by_text(room_number).first).to_be_visible()


@pytest.mark.regression
def test_admin_edit_room(admin_page: Page):
    rooms_page = AdminRoomsPage(admin_page)
    rooms_page.open_rooms_tab()

    # Creează o cameră dedicată acestui test (izolare completă)
    room_number = str(random.randint(300, 999))
    rooms_page.create_room(
        room_name=room_number,
        room_type="Single",
        accessible="true",
        price="120",
        features=["WiFi"],
    )
    expect(admin_page.get_by_text(room_number).first).to_be_visible()

    # Deschide și editează camera creată
    new_description = f"Updated QA room {fake.word()} {random.randint(1000, 9999)}"
    rooms_page.open_room_by_name(room_number)
    rooms_page.edit_current_room(
        room_type="Suite",
        price="275",
        description=new_description,
    )

    expect(admin_page.locator("body")).to_contain_text(new_description)