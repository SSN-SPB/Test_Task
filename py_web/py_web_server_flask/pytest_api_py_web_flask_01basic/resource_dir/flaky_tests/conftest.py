import pytest
from py_web.py_web_server_flask.pytest_api_py_web_flask_01basic.logger.logger import (
    Logger,
)


@pytest.fixture(scope="session")
def test_logger():
    logger = Logger(name="Flask API Tests")
    return logger
