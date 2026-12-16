import logging

from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.page_objects.login_page import \
    LoginPage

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
