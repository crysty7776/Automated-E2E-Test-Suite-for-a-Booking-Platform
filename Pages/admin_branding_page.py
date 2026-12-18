from playwright.sync_api import Page, expect


class AdminBrandingPage:
    def __init__(self, page: Page):
        self.page = page
        self.branding_nav_link = page.get_by_role("link", name="Branding")
        self.report_nav_link = page.get_by_role("link", name="Report")
        self.name_input = page.get_by_role("textbox", name="Enter B&B name")
        self.image_url_input = page.get_by_role("textbox", name="Enter image url")
        self.submit_button = page.get_by_role("button", name="Submit")
        self.success_modal_text = page.get_by_text("Branding updated!")
        self.close_modal_button = page.get_by_role("button", name="Close")

    def open_branding_tab(self):
        self.branding_nav_link.click()
        expect(self.name_input).not_to_have_value("")

    def update_branding(self, name: str, image_url: str):
        self.name_input.fill(name)
        self.image_url_input.fill(image_url)
        self.submit_button.click()

    def navigate_away_and_return(self):
        self.close_modal_button.click()
        self.report_nav_link.click()
        self.branding_nav_link.click()
        self.name_input.wait_for(state="visible")