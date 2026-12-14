# https://www.codewars.com/kata/5254ca2719453dcc0b00027d/train/python

from itertools import permutations as intertools_permutations


def permutations(s):
    iterim_list = list(intertools_permutations(list(s)))
    result = ["".join(x) for x in iterim_list]
    return list(set(result))


def main():
    print(permutations("aabb"))
    print(sorted(permutations("aabb")))
    assert sorted(permutations("aabb")) == [
        "aabb",
        "abab",
        "abba",
        "baab",
        "baba",
        "bbaa",
    ]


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
