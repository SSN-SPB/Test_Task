# https://www.codewars.com/kata/51b66044bce5799a7f000003/train/python

import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(message)s")
logger = logging.getLogger(__name__)


def return_roman(n, my_dict):
    keys = [k for k, v in my_dict.items() if v <= n]
    logger.info(f"keys: {keys}")
    return keys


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
        while val > 0:
            current_checking = return_roman(val, RomanNumerals.romanMap)[-1]
            if val == RomanNumerals.romanMap[current_checking]:
                result += current_checking
                return result
            else:
                result += current_checking
            val -= RomanNumerals.romanMap[current_checking]
        return "Result is not found. Please check the input value."

    @staticmethod
    def from_roman(roman_num: str) -> int:
        if len(roman_num) == 1:
            return RomanNumerals.romanMap[roman_num[0]]
        result = 0
        x = 1
        while x < len(roman_num):
            couple = roman_num[x - 1] + roman_num[x]
            if couple in RomanNumerals.romanMap.keys():
                result = result + RomanNumerals.romanMap[couple]
                x += 2
            else:
                result = result + RomanNumerals.romanMap[roman_num[x - 1]]
                x += 1
                if x == len(roman_num):
                    result = result + RomanNumerals.romanMap[roman_num[x - 1]]
        return result


def main():
    logger.info(f" final: {RomanNumerals.to_roman(9)}")
    assert RomanNumerals.to_roman(9) == "IX"
    assert RomanNumerals.to_roman(10) == "X"
    assert RomanNumerals.to_roman(11) == "XI"
    assert RomanNumerals.to_roman(13) == "XIII"
    assert RomanNumerals.to_roman(14) == "XIV"
    assert RomanNumerals.to_roman(15) == "XV"
    assert RomanNumerals.to_roman(16) == "XVI"
    assert RomanNumerals.to_roman(18) == "XVIII"
    assert RomanNumerals.to_roman(19) == "XIX"
    assert RomanNumerals.to_roman(39) == "XXXIX"
    assert RomanNumerals.to_roman(1000) == "M"
    assert RomanNumerals.from_roman("XXXIX") == 39
    assert RomanNumerals.from_roman("XXI") == 21
    assert RomanNumerals.from_roman("I") == 1


if __name__ == "__main__":
    main()
