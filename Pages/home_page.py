from playwright.sync_api import Page


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.name_input = page.get_by_test_id("ContactName")
        self.email_input = page.get_by_test_id("ContactEmail")
        self.phone_input = page.get_by_test_id("ContactPhone")
        self.subject_input = page.get_by_test_id("ContactSubject")
        self.description_input = page.get_by_test_id("ContactDescription")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.success_message = page.get_by_text("Thanks for getting in touch")
        self.error_alert = page.locator(".alert-danger")

    def open(self, base_url: str):
        self.page.goto(base_url)

    def submit_contact_form(
        self, name: str, email: str, phone: str, subject: str, description: str
    ):
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.phone_input.fill(phone)
        self.subject_input.fill(subject)
        self.description_input.fill(description)
        self.submit_button.click()