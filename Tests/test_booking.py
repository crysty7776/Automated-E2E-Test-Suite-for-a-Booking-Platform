import random
from datetime import datetime, timedelta
import pytest
from faker import Faker
from playwright.sync_api import Page, expect
from Pages.booking_page import BookingPage

fake = Faker()


def _random_future_dates() -> tuple[str, str]:
    offset = random.randint(30, 365)
    checkin = (datetime.now() + timedelta(days=offset)).strftime("%Y-%m-%d")
    checkout = (datetime.now() + timedelta(days=offset + 2)).strftime("%Y-%m-%d")
    return checkin, checkout


@pytest.mark.smoke
def test_book_room_with_dynamic_dates(page: Page, base_url: str):
    checkin, checkout = _random_future_dates()
    booking = BookingPage(page)

    booking.open_reservation(base_url, room_id=1, checkin=checkin, checkout=checkout)
    booking.complete_reservation(
        firstname=fake.first_name(),
        lastname=fake.last_name(),
        email=fake.email(),
        phone=fake.numerify("07##########"),
    )

    expect(booking.booking_confirmed_text).to_be_visible()


@pytest.mark.regression
def test_book_room_missing_guest_details_shows_error(page: Page, base_url: str):
    checkin, checkout = _random_future_dates()
    booking = BookingPage(page)

    booking.open_reservation(base_url, room_id=1, checkin=checkin, checkout=checkout)
    booking.reserve_now_button.click()
    booking.reserve_now_button.click()

    expect(booking.error_alert).to_be_visible()