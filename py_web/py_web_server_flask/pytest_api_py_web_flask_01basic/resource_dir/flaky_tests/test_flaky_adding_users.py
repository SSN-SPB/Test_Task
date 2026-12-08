import pytest

from ..requests import adding_user
from ..resourse_data import USER_PAGE_ENDPOINT
from ..users_data import NEW_USER

SHARED_EMAIL = "flaky_experiment@example.com"


@pytest.mark.flaky_experiment
class TestFlakyAddingUsers:

    def test_adding_user_first(self, test_logger):

        response_code, response_message = adding_user(
            endpoint=USER_PAGE_ENDPOINT,
            user_city=NEW_USER["city"],
            user_email=SHARED_EMAIL,
            first_name=NEW_USER["name"],
            last_name="First",
        )
        test_logger.info(response_message)
        assert response_code == 201

    def test_adding_user_second(self, test_logger):

        response_code, response_message = adding_user(
            endpoint=USER_PAGE_ENDPOINT,
            user_city=NEW_USER["city"],
            user_email=SHARED_EMAIL,
            first_name=NEW_USER["name"],
            last_name="Second",
        )
        test_logger.info(response_message)
        assert response_code == 201
