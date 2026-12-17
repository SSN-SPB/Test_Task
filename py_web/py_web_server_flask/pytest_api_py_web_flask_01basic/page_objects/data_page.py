from playwright.sync_api import Page


class DataPage:
    def __init__(self, page: Page):
        self.page = page
        self.input_first_name_text_field = "#first-name"
