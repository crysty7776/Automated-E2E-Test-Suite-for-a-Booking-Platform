import pytest
from faker import Faker
from playwright.sync_api import Page, expect
from Pages.admin_branding_page import AdminBrandingPage

fake = Faker()


@pytest.mark.regression
def test_admin_update_branding(admin_page: Page):
    branding_page = AdminBrandingPage(admin_page)
    branding_page.open_branding_tab()

    new_name = f"QA Hotel {fake.lexify('??????')}"

    # Verificam atat request-ul HTTP PUT cat si confirmarea in UI
    with admin_page.expect_response(
        lambda r: "branding" in r.url and r.request.method == "PUT"
    ) as response_info:
        branding_page.update_branding(
            name=new_name,
            image_url="https://automationintesting.online/images/rbp-logo.jpg",
        )

    assert response_info.value.status in (200, 202)
    expect(branding_page.success_modal_text).to_be_visible()

    branding_page.close_modal_button.click()
    expect(branding_page.success_modal_text).not_to_be_visible()