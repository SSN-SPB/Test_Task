# https://www.codewars.com/kata/51b66044bce5799a7f000003/train/python


def return_roman(n, my_dict):
    keys = [k for k, v in my_dict.items() if v < n]
    print(keys)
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
    print(return_roman(8, RomanNumerals.romanMap))


if __name__ == "__main__":
    main()


# The best solution:
# from more_itertools import distinct_permutations
#
# def permutations(s):
#     return [''.join(x) for x in distinct_permutations(s)]
#
# or
# def permutations(string):
#     return list("".join(p) for p in set(itertools.permutations(string)))
