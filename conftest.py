import os
import re
import pytest
from playwright.sync_api import Page, expect
from Pages.admin_login_page import AdminLoginPage

BASE_URL = os.getenv("BASE_URL", "https://automationintesting.online/")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "password")


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture
def admin_page(page: Page) -> Page:
    """Deschide site-ul si face login automat in panoul de Admin."""
    login_page = AdminLoginPage(page)
    login_page.open(BASE_URL)
    login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)
    expect(login_page.logout_button).to_be_visible()
    return page