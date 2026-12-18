import pytest
from playwright.sync_api import Page, expect
from Pages.admin_login_page import AdminLoginPage
from conftest import ADMIN_USERNAME, ADMIN_PASSWORD


@pytest.mark.smoke
def test_admin_login_success(page: Page, base_url: str):
    login_page = AdminLoginPage(page)
    login_page.open(base_url)
    login_page.login(ADMIN_USERNAME, ADMIN_PASSWORD)

    expect(login_page.logout_button).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize(
    "username, password",
    [
        ("admin", "parola_gresita"),
        ("user_inexistent", "password"),
        ("cutarescutest", "cutarescutest123"),
    ],
    ids=["wrong_password", "wrong_username", "both_invalid"],
)
def test_admin_login_invalid_credentials(
    page: Page, base_url: str, username: str, password: str
):
    login_page = AdminLoginPage(page)
    login_page.open(base_url)
    login_page.login(username, password)

    expect(login_page.error_message).to_be_visible()