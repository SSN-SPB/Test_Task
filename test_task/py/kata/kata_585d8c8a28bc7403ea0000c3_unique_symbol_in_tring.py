# https://www.codewars.com/kata/585d8c8a28bc7403ea0000c3/train/python
"""
There is an array of strings. All strings contains
similar letters except one. Try to find it!

find_uniq([ 'Aa', 'aaa', 'aaaaa', 'BbBb', 'Aaaa', 'AaAaAa', 'a' ]) # => 'BbBb'
find_uniq([ 'abc', 'acb', 'bac', 'foo', 'bca', 'cab', 'cba' ]) # => 'foo'
Strings may contain spaces. Spaces are not significant, only non-spaces
symbols matters. E.g. string that contains only spaces is like empty string.

It’s guaranteed that array contains more than 2 strings.
"""

# tested_list =  ['a', 'r', 'r', 'r']
tested_list = ["Aa", "aaa", "aaaaa", "BbBb", "Aaaa", "AaAaAa", "a"]
# expected_value = 'a'
expected_value = "BbBb"


def find_uniq(arr):
    a = set(arr[0].lower().strip())
    b = set(arr[1].lower().strip())
    c = set(arr[2].lower().strip())

    reference = sorted(b if c == b else a)

    for x in arr:
        if sorted(list(set(x.lower().strip()))) != reference:
            return x


def main():
    result = find_uniq(tested_list)
    print(result)
    assert result == expected_value


if __name__ == "__main__":
    main()
