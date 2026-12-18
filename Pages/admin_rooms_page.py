from playwright.sync_api import Page


class AdminRoomsPage:
    def __init__(self, page: Page):
        self.page = page
        self.rooms_nav_link = page.get_by_role("link", name="Rooms")
        self.room_name_input = page.get_by_test_id("roomName")
        self.room_type_select = page.locator("#type")
        self.accessible_select = page.locator("#accessible")
        self.room_price_input = page.locator("#roomPrice")
        self.create_button = page.get_by_role("button", name="Create")
        self.room_rows = page.locator("[id^='room']")

        # Edit room form
        self.edit_button = page.get_by_role("button", name="Edit")
        self.edit_type_select = page.get_by_label("Type:")
        self.edit_price_input = page.get_by_role("textbox", name="Room price:")
        self.edit_description_input = page.get_by_role("textbox", name="Description")
        self.update_button = page.get_by_role("button", name="Update")

    def open_rooms_tab(self):
        self.rooms_nav_link.click()
        self.room_name_input.wait_for(state="visible")

    def create_room(
        self,
        room_name: str,
        room_type: str,
        accessible: str,
        price: str,
        features: list[str] | None = None,
    ):
        self.room_name_input.fill(room_name)
        self.room_type_select.select_option(room_type)
        self.accessible_select.select_option(accessible)
        self.room_price_input.fill(price)

        if features:
            for feature in features:
                self.page.get_by_role("checkbox", name=feature).check()

        self.create_button.click()

    def open_room_by_name(self, room_name: str):
        self.page.locator("[id^='room']", has_text=room_name).first.click()
        self.edit_button.wait_for(state="visible")

    def edit_current_room(self, room_type: str, price: str, description: str):
        self.edit_button.click()
        self.edit_type_select.select_option(room_type)
        self.edit_price_input.fill(price)
        self.edit_description_input.fill(description)
        self.update_button.click()