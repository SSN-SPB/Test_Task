# https://www.codewars.com/kata/54ba84be607a92aa900000f1
"""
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


def is_isogram(string):
    for x in string.lower():
        if string.lower().count(x) > 1:
            return False
    return True


def main():
    print(is_isogram("Dermatoglyphics"))
    assert is_isogram("Dermatoglyphics") is True
    assert is_isogram("aba") is False
    assert is_isogram("moOse") is False
    assert is_isogram("") is True


if __name__ == "__main__":
    main()
