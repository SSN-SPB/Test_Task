import logging

import pytest

from kata_014_520b9d2ad5c005041100000f_modify_words import pig_it

logging.basicConfig(level=logging.INFO, format="%(lineno)d - %(message)s")
logger = logging.getLogger(__name__)

TEST_DATA = [
    ("Pig latin is cool", "igPay atinlay siay oolcay"),
    ("Pig latin is cools", "igPay atinlay siay oolscay"),
    ("Pig latin is cool ?", "igPay atinlay siay oolcay ?"),
]


@pytest.mark.parametrize("input_string, modified_string", TEST_DATA)
def test_modified_string(input_string, modified_string, code_of_test):
    logger.info(f"code of test is: {code_of_test}")
    logger.info(pig_it(input_string))
    assert pig_it(input_string) == modified_string
