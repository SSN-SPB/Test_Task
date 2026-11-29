# This code demonstrates the difference between slicing and
# using the reversed() function in Python,
# especially when dealing with mutable objects like lists.
# slicing creates a new list,
# while reversed() returns an iterator that can be converted to a list.

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

enclosed_list = [1, [7, 2], 9, 11, 8, [4, 7, 6], 15]


def return_reverse_slice(test_list: list) -> list:
    return test_list[::-1]


def return_reversed_list(test_list: list) -> list:
    return list(reversed(test_list))


def main():
    reversed_list = return_reversed_list(enclosed_list)
    sliced_list = return_reverse_slice(enclosed_list)
    logger.info(sliced_list)
    logger.info(reversed_list)
    logger.info(enclosed_list)
    # enclosed_list[1] = [7, 2, 11]  # it creates new enclosed_list[1]
    enclosed_list[1].append(11)  # it modifies the existing enclosed_list[1]
    logger.info(sliced_list)  # [15, [4, 7, 6], 8, 11, 9, [7, 2, 11], 1]
    logger.info(reversed_list)  # [15, [4, 7, 6], 8, 11, 9, [7, 2, 11], 1]
    logger.info(enclosed_list)  # [1, [7, 2, 11], 9, 11, 8, [4, 7, 6], 15]


if __name__ == "__main__":
    main()
