# https://www.codewars.com/kata/51b66044bce5799a7f000003/train/python

import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(lineno)d - %(message)s"
)
logger = logging.getLogger(__name__)


def get_list_of_roman_keys(n, my_dict):
    return [k for k, v in my_dict.items() if v <= n]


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
            # Get the largest roman numeral whose value
            # is less than or equal to val
            roman_key = get_list_of_roman_keys(val, RomanNumerals.romanMap)[-1]
            # Add the roman numeral to the result
            result += roman_key
            # Decrease the value of val by the value of the roman numeral
            val -= RomanNumerals.romanMap[roman_key]
        return result

    @staticmethod
    def from_roman(roman_num: str) -> int:
        result = 0
        while len(roman_num) > 0:
            # if the first two characters of the roman numeral
            # are in the romanMap keys, then two characters substring
            # is used to get value and trim from the roman_num string,
            # otherwise only the first character is treated as a roman
            # numeral and trimmed from the string
            checked_substring = (
                roman_num[0:2]
                if roman_num[0:2] in RomanNumerals.romanMap.keys()
                else roman_num[0]
            )
            result += RomanNumerals.romanMap[checked_substring]
            # Remove the checked_substring  from the roman_num string
            roman_num = roman_num.removeprefix(checked_substring)
        return result

    # "standard" version
    # @staticmethod
    # def from_roman(roman_num: str) -> int:
    #     if len(roman_num) == 1:
    #         return RomanNumerals.romanMap[roman_num[0]]
    #     result = 0
    #     x = 0
    #     while x < len(roman_num) - 1:
    #         couple = roman_num[x] + roman_num[x + 1]
    #         # Checking if the couple is in the romanMap keys,
    #         # if yes then add the value to result and increment x by 2
    #         if couple in RomanNumerals.romanMap.keys():
    #             result = result + RomanNumerals.romanMap[couple]
    #             x += 2
    #         else:
    #             # Checking if the couple is not in the romanMap keys,
    #             # add the value of first character of couple to
    #             # result and increment x by 1 to check
    #             # the next couple in the next iteration
    #             result = result + RomanNumerals.romanMap[roman_num[x]]
    #             x += 1
    #             # Checking if increased x corresponds to the last
    #             # element of string add value of the next element
    #             # taken from dict
    #             if x == len(roman_num) - 1:
    #                 result = result + RomanNumerals.romanMap[roman_num[x]]
    #     return result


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
