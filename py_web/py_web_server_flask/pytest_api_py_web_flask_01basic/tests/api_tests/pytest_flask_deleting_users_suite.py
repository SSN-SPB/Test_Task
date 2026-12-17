import pytest
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.resource_dir.requests import (
    deleting_user_by_id,
    get_page_data,
)
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.resource_dir.resourse_data import (
    RESPONSE_MESSAGES,
    USER_PAGE_ENDPOINT,
)
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.service_functions.service_funtions_api import (
    define_userid_by_email,
    get_random_email,
)


@pytest.mark.deleting_users
class TestClassDeletingUsersPage:

    def test_deleting_last_user_in_list(self, test_logger):
        """Test checks the response code of deleting the last user"""
        _, initial_list = get_page_data(USER_PAGE_ENDPOINT)
        selected_id = initial_list[-1]["UserID"]
        deleting_response_code, deleting_response = deleting_user_by_id(
            USER_PAGE_ENDPOINT, selected_id
        )
        assert deleting_response_code == 200
        assert deleting_response["message"] == RESPONSE_MESSAGES[
            "SUCCESSFUL_DELETION_MESSAGE"
        ].format(selected_id)

    def test_deleting_user_by_email(self, test_logger):
        """Test checks the response code of deleting user with
        random email
        """
        _, initial_list = get_page_data(USER_PAGE_ENDPOINT)
        test_logger.debug(initial_list)
        random_email = get_random_email(initial_list)
        test_logger.debug(random_email)
        user_id = define_userid_by_email(initial_list, random_email)
        test_logger.debug(user_id)
        deleting_response_code, deleting_response = deleting_user_by_id(
            USER_PAGE_ENDPOINT, user_id
        )
        _, modified_list = get_page_data(USER_PAGE_ENDPOINT)
        test_logger.debug(modified_list)
        checking_email = define_userid_by_email(modified_list, random_email)
        test_logger.debug(checking_email)
        assert deleting_response_code == 200
        assert deleting_response["message"] == RESPONSE_MESSAGES[
            "SUCCESSFUL_DELETION_MESSAGE"
        ].format(user_id)
        assert checking_email == f"User with email {random_email} is not found"
