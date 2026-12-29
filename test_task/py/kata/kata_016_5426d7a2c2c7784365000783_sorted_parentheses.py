# https://www.codewars.com/kata/5426d7a2c2c7784365000783/train/python

from itertools import permutations


def validate_parentheses(list_with_parentheses: list) -> list:
    result_list = []
    for x in list_with_parentheses:
        indicator = True
        count_a, count_b = 0, 0
        for element in x:
            if element == "(":
                count_a += 1
            else:
                count_b += 1
            if count_b > count_a:
                indicator = False
                break
        if indicator and x not in result_list:
            result_list.append(x)
    return result_list


# def combine_string_from_list(tested_list: list) -> list:
#     result_list = []
#     for x in tested_list:
#         iterim = "".join(x)
#         if iterim not in result_list:
#             result_list.append(iterim)
#     return result_list


def balanced_parens(n):
    combinations = validate_parentheses(list(permutations("()" * n)))
    print(f"combinations - {combinations}")
    # new_list = combine_string_from_list(combinations)
    print(f"result: {[''.join(x) for x in combinations]}")
    return ["".join(x) for x in combinations]


def main():
    print(balanced_parens(5))
    t = permutations(")(" * 2)
    for item in t:
        print(item)


if __name__ == "__main__":
    main()
