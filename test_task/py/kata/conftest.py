import pytest
import requests
from _pytest.config import Parser


def pytest_addoption(parser: Parser):
    parser.addoption(
        "--code_of_test",
        action="store",
        default="kato_test",
        help="Specify relevant code for this test",
    )


@pytest.fixture(scope="function")
def code_of_test(request):
    return request.config.getoption("--code_of_test")
