# https://www.codewars.com/kata/585d7d5adb20cf33cb000235
# failed for large number?
import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def find_uniq(xs):
    return [n for n in xs if xs.count(n) == 1][0]


#     for x in xs:
#         if xs.count(x) == 1:
#             return x


def main():
    logger.info(f"Found value: {find_uniq([1, 1, 1, 2, 1, 1])}")
    assert find_uniq([1, 1, 1, 2, 1, 1]) == 2
    assert find_uniq([1, 1, 1, 1, 1, 3]) == 3
    assert find_uniq([7, 1, 1, 1, 1, 1]) == 7


if __name__ == "__main__":
    main()
