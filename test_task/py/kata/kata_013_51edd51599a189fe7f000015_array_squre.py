# https://www.codewars.com/kata/51edd51599a189fe7f000015/train/python

import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(lineno)d - %(message)s"
)
logger = logging.getLogger(__name__)

a1 = [1, 2, 3]
a2 = [4, 5, 6]


def solution(array_a, array_b):
    result = 0
    for x in range(0, len(array_a)):
        result += ((array_a[x] - array_b[x]) ** 2) / len(array_a)
    return result


def main():
    logger.info(solution(a1, a2))
    assert solution(a1, a2) == 9


if __name__ == "__main__":
    main()


# best solution
# return sum((x - y)**2 for x, y in zip(a, b)) / len(a)
