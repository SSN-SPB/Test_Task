import logging

import pytest

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(lineno)d - %(message)s"
)
logger = logging.getLogger(__name__)

list_key = ["a", "b", "c", "b"]
list_value = [0, 1, 2, 3, 4, 5, 6, 7]

TEST_DATA_GET_DICT = [
    (list(zip(list_key, list_value)), {"a": 0, "b": 3, "c": 2}),
    ([("a", 0), ("b", 1), ("c", 2), ("b", 3)], {"a": 0, "b": 3, "c": 2}),
    ([("b", 1), ("c", 2), ("d", 3)], {"b": 1, "c": 2, "d": 3}),
]


def get_zip(list_one: list, list_two: list) -> list:
    return list(zip(list_one, list_two))


@pytest.mark.parametrize("test_tuple_list, expected_dict", TEST_DATA_GET_DICT)
def test_get_list_of_int(test_tuple_list, expected_dict):
    result = {name: value for name, value in test_tuple_list}
    # format of logger is taken from pytest.ini file
    logger.info(result)
    assert result == expected_dict


def main():
    target_list = get_zip(list_key, list_value)
    logger.info(target_list)
    result = {name: value for name, value in target_list}
    logger.info(result)
    assert result == {"a": 0, "b": 3, "c": 2}


if __name__ == "__main__":
    main()
