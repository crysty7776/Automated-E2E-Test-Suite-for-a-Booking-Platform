from playwright.sync_api import Page


class BookingPage:
    def __init__(self, page: Page):
        self.page = page
        self.reserve_now_button = page.get_by_role("button", name="Reserve Now")
        self.firstname_input = page.get_by_role("textbox", name="Firstname")
        self.lastname_input = page.get_by_role("textbox", name="Lastname")
        self.email_input = page.get_by_role("textbox", name="Email")
        self.phone_input = page.get_by_role("textbox", name="Phone")
        self.booking_confirmed_text = page.get_by_text("Booking Confirmed")
        self.error_alert = page.locator(".alert-danger")

    def open_reservation(
        self, base_url: str, room_id: int, checkin: str, checkout: str
    ):
        self.page.goto(
            f"{base_url}reservation/{room_id}?checkin={checkin}&checkout={checkout}"
        )

    def complete_reservation(
        self, firstname: str, lastname: str, email: str, phone: str
    ):
        self.reserve_now_button.click()
        self.firstname_input.fill(firstname)
        self.lastname_input.fill(lastname)
        self.email_input.fill(email)
        self.phone_input.fill(phone)
        self.reserve_now_button.click()