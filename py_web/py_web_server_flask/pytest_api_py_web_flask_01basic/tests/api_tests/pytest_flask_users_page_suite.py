import pytest
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.resource_dir import (
    resourse_data,
)
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.resource_dir.requests import (
    get_page_data,
)
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.service_data.pages_content import (
    initial_users,
)


@pytest.fixture(scope="class")
def users_response(request):
    endpoint = request.cls.ENDPOINT
    return get_page_data(endpoint)


class TestClassUsersPage:

    TESTED_PAGE = "/api/users"
    ENV_URL = resourse_data.BASE_URL
    ENDPOINT = ENV_URL + TESTED_PAGE

    def test_code_is_200(self, users_response, test_logger):
        response_code, _ = users_response
        checked_value = response_code == 200
        test_logger.info(
            "The response code = 200 is: {}".format(checked_value)
        )
        assert checked_value

    def test_users_are_returned(self, users_response, test_logger):
        tested_response = list(users_response[1])
        checked_value = True
        for i in range(0, 6):
            if tested_response[i] != initial_users[i]:
                checked_value = False

        test_logger.info(f"The initial users are preserved: {checked_value}")
        assert checked_value

    def _test_number_of_initial_users(self, users_response, test_logger):
        _, tested_response = users_response
        checked_value = len(users_response) == 8
        test_logger.info(
            "The users response matches the expected data: {}".format(
                checked_value
            )
        )
        assert checked_value
