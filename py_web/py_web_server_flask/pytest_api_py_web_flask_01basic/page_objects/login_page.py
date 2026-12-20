from playwright.sync_api import Page

from ..service_data.ui_test_data import URL_DATA


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.login_button = "#loginButton"
        self.input_name_text_field = "#username"
        self.input_password_text_field = "#password"

    def goto(self):
        self.page.goto(URL_DATA["UI_LOGON_PAGE"])

    def get_login_button_text(self):
        text = self.page.locator(self.login_button).inner_text()
        return text

    # def search_box_visible(self):
    #     return self.page.is_visible(self.field_next)
    #
    # def make_screen_shot(self, actual_image):
    #     self.page.screenshot(path=actual_image, full_page=True)
