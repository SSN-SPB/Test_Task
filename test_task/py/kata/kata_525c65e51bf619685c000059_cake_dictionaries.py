# https://www.codewars.com/kata/525c65e51bf619685c000059/train/python

import sys
from math import floor

recipe1 = {"cream": 200, "flour": 300, "sugar": 150, "milk": 100, "oil": 100}
available1 = {
    "sugar": 1700,
    "flour": 20000,
    "milk": 20000,
    "oil": 30000,
    "cream": 5000,
}


def cakes(recipe, available):
    required = recipe.keys()
    disposed = available.keys()
    result = sys.maxsize
    for x in required:
        if x not in disposed:
            return 0
        if recipe[x] > available[x]:
            return 0
        else:
            result = min(result, floor(available[x] / recipe[x]))

    return result


def main():
    print(cakes(recipe1, available1))
    # assert solution(4) == 3
    # assert solution(3) == 0
    # assert solution(-3) == 0
    # assert solution(20) == 78
    # assert solution(0) == 0


if __name__ == "__main__":
    main()
