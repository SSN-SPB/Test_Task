# https://www.codewars.com/kata/585d7d5adb20cf33cb000235
# run with logger use pytest option: -v --log-cli-level=INFO
import logging

import pytest

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def find_uniq(xs):
    return [x for x in set(xs) if xs.count(x) == 1][0]


#     for x in set(xs):
#         if xs.count(x) == 1:
#             return x


RESULT_LIST = [
    ([1, 1, 1, 2, 1, 1], 2),
    ([1, 1, 1, 1, 1, 3], 3),
    ([7, 1, 1, 1, 1, 1], 7),
]


@pytest.mark.parametrize("tested_list, expected_value", RESULT_LIST)
def test_find_uniq(tested_list, expected_value):
    """Test verifies function find_uniq for different values"""
    logger.info(f"Tested list is {tested_list}")
    assert find_uniq(tested_list) == expected_value
