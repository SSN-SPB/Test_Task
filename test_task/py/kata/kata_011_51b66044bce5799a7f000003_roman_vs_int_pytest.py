import logging

import pytest

from kata_011_51b66044bce5799a7f000003_roman_vs_int import RomanNumerals

# Run with log
# pytest --log-cli-level=INFO .\kata_011_51b66044bce5799a7f000003_roman_vs_int_pytest.py

logging.basicConfig(
    level=logging.INFO, format="Line - %(lineno)d -%(message)s"
)
logger = logging.getLogger(__name__)

ROMAN_TO_INT_DATA = [
    ("I", 1),
    ("IX", 9),
    ("XXI", 21),
]


@pytest.mark.parametrize("roman, arabic", ROMAN_TO_INT_DATA)
def test_roman_to_int(roman: str, arabic: int):
    logger.info(f"Roman {roman} to integer test is {arabic}")
    assert RomanNumerals.from_roman(roman) == arabic


@pytest.mark.parametrize("roman, arabic", ROMAN_TO_INT_DATA)
def test_int_to_roman(roman: str, arabic: int):
    logger.info(f"From {arabic} to Roman test is {roman}")
    assert RomanNumerals.to_roman(arabic) == roman
