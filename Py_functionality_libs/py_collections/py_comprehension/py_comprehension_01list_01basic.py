import logging

import pytest

logging.basicConfig(level=logging.INFO, format="%(lineno)d - %(message)s")
logger = logging.getLogger(__name__)

TEST_DATA_GET_LIST = [
    (5, [0, 1, 2, 3, 4]),
    (1, [0]),
    (3, [0, 1, 2]),
]


def get_list_of_int(n: int) -> list:
    return [x for x in range(0, n)]


@pytest.mark.parametrize("test_number, expected_list", TEST_DATA_GET_LIST)
def test_get_list_of_int(test_number, expected_list):
    # format of logger is taken from pytest.ini file
    logger.info(get_list_of_int(test_number))
    assert get_list_of_int(test_number) == expected_list


def main():
    logger.info(get_list_of_int(5))
    assert get_list_of_int(5) == [0, 1, 2, 3, 4]


if __name__ == "__main__":
    main()
