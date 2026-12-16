# https://www.codewars.com/kata/51b66044bce5799a7f000003/train/python

import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger(__name__)


def return_roman(n, my_dict):
    keys = [k for k, v in my_dict.items() if v < n]
    print(keys)
    logger.info(keys)
    return keys[-1]


class RomanNumerals:
    romanMap = {
        "I": 1,
        "IV": 4,
        "V": 5,
        "IX": 9,
        "X": 10,
        "XL": 40,
        "L": 50,
        "XC": 90,
        "C": 100,
        "CD": 400,
        "D": 500,
        "CM": 900,
        "M": 1000,
    }

    @staticmethod
    def to_roman(val: int) -> str:
        result = ""
        return ""

    @staticmethod
    def from_roman(roman_num: str) -> int:
        return 0


def main():
    logger.info(f"Selected: {return_roman(8, RomanNumerals.romanMap)}")


if __name__ == "__main__":
    main()


