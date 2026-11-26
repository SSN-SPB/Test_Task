import copy
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s\t%(message)s",
    datefmt="%Y-%m-%d_%H-%M-%S",
)
logger = logging.getLogger(__name__)


def make_copy(tested_list: list):
    copied_list = copy.copy(tested_list)
    return copied_list


def main():
    to_test_list = [[1, 2], [3, 4]]
    copied_list = make_copy(to_test_list)
    to_test_list[1].append(["new_list"])
    print(copied_list)
    logger.info(f"copied_list: {copied_list}")
    logger.info(f"initial_list: {to_test_list}")
    assert copied_list == [[1, 2], [3, 4, ["new_list"]]]


if __name__ == "__main__":
    main()
