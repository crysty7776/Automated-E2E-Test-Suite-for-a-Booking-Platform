import re
from playwright.sync_api import Page


class AdminLoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.admin_link = page.get_by_role("link", name="Admin", exact=True)
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.logout_button = page.get_by_text(re.compile(r"logout", re.IGNORECASE))
        self.error_message = page.get_by_text("Invalid credentials")

    def open(self, base_url: str):
        self.page.goto(base_url)
        self.admin_link.click()

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()