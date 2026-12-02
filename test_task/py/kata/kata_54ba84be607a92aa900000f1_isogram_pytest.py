# https://www.codewars.com/kata/54ba84be607a92aa900000f1
"""
This suit contains pytest for isogram method:
To see the log run command:
pytest .kata_54ba84be607a92aa900000f1_isogram_pytest.py -v --log-cli-level=INFO

An isogram is a word that has no repeating letters,
consecutive or non-consecutive. Implement a function
that determines whether a string that contains only
letters is an isogram. Assume the empty string
is an isogram. Ignore letter case.

Example: (Input --> Output)

"Dermatoglyphics" --> true
"aba" --> false
"moOse" --> false (ignore letter case)
"""

import pytest
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s\t%(message)s")
logger = logging.getLogger(__name__)


def is_isogram(string):
    for x in string.lower():
        if string.lower().count(x) > 1:
            return False
    return True


RESPONSE_LIST = [
    ("Dermatoglyphics", True),
    ("aba", False),
    ("moOse", False),
]


@pytest.mark.parametrize("tested_string, boolean_result", RESPONSE_LIST)
def test_check_isogram(tested_string, boolean_result):
    logger.info(
        f" the result for string '{tested_string}' is {is_isogram(tested_string)}"
    )
    assert is_isogram(tested_string) is boolean_result
