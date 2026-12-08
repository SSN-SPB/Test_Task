# https://www.codewars.com/kata/52fba66badcd10859f00097e
# https://www.codewars.com/kata/52fba66badcd10859f00097e/train/python
"""Trolls are attacking your comment section!

A common way to deal with this situation is to remove
all of the vowels from the trolls' comments, neutralizing the threat.

Your task is to write a function that takes a string
and return a new string with all vowels removed.

For example, the string "This website is for losers
LOL!" would become "Ths wbst s fr lsrs LL!".

Note: for this kata y isn't considered a vowel.
"""


def disemvowel(string_):
    result_string = ""
    for x in string_:
        # if x not in ("a", "e", "i", "o", "u", "A", "E", "I", "O", "U"):
        if x.lower() not in "aeiou":
            result_string += str(x)
    return result_string


def main():
    print(disemvowel("Hello world"))
    assert "Hll wrld" == disemvowel("Hello world")


def test_single():
    print(disemvowel("Hello world"))
    assert "Hll wrld" == disemvowel("Hello world")


if __name__ == "__main__":
    main()
