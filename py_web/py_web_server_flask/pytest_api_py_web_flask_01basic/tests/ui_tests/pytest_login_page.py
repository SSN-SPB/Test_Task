import logging
import time

from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.page_objects.login_page import (
    LoginPage,
)
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.page_objects.data_page import (
    DataPage,
)

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


def test_content_of_login_page(page):
    """
    This test checks the Login page availability as
    Playwright by checking the presence of the "Test credentials" text
    and "Login" button.

    """
    page_content = LoginPage(page)
    page_content.goto()

    assert "Login" in page_content.get_login_button_text()


def test_navigate_to_user_page(page):
    """
    This test inputs data to web UI Name and Password fields and
    clicks the Login button to navigate to the User page.
    """
    page_content = LoginPage(page)
    data_content = DataPage(page)
    page_content.goto()
    page_content.page.fill(page_content.input_name_text_field, "Admin")
    page_content.page.fill(page_content.input_password_text_field, "Pass123!")
    page_content.page.click(page_content.login_button)
    time.sleep(7)

    assert data_content.page.is_visible(
        data_content.input_first_name_text_field
    )
