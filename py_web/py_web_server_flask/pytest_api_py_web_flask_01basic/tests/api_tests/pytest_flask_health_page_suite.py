import pytest


@pytest.mark.health_page
class TestClassHealthPage:

    def test_code_is_200(self, health_response, test_logger):
        response_code, _ = health_response
        assert response_code == 200

    def test_status_ok(self, health_response, test_logger):
        _, tested_response = health_response
        test_logger.info(health_response)
        assert tested_response["status"] == "ok"

    def test_service_name(self, health_response, test_logger):
        _, tested_response = health_response
        assert tested_response["service"] == "flask-training"
