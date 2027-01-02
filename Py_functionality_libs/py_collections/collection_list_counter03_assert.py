from collections import Counter
import logging

logging.basicConfig(level=logging.INFO, format="%(lineno)d - %(message)s")
logger = logging.getLogger(__name__)


def compare_string_counting(str_one: str, str_two: str) -> bool:
    a = Counter(str_one)
    b = Counter(str_two)
    print(a)
    print(b)
    logger.info(a)
    logger.info(b)
    return a == b


def main():
    print(compare_string_counting("abb", "bab"))
    assert compare_string_counting("abb", "bab")


if __name__ == "__main__":
    main()
