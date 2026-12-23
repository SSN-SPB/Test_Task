# https://www.codewars.com/kata/51ba717bb08c1cd60f00002f/train/python

import logging

logging.basicConfig(level=logging.INFO, format=f"%(lineno)d: %(message)s")
logger = logging.getLogger(__name__)


def solution(args):
    result = ""
    x = 1
    hyphen_indicator = False
    while x < len(args):
        logger.info(f"new x: {x} args[x]: {args[x]}")
        logger.info(f"new x-1: {x-1} args[x]: {args[x-1]}")
        logger.info(f"result[:-1]: {result[:-1]} ")
        if args[x] != args[x - 1] + 1 and result[:-1] != "-":
            result = result + "," + str(args[x])
        elif not hyphen_indicator:
            result = result + "-"
            hyphen_indicator = True
        logger.info(f"for x {x} with value {args[x]} the result is {result}")
        x += 1
    result = str(args[0]) + "," + result

    return result


def main():
    logger.info(
        solution(
            [
                -6,
                -3,
                -2,
                -1,
                0,
                1,
                3,
                4,
                5,
                7,
                8,
                9,
                10,
                11,
                14,
                15,
                17,
                18,
                19,
                20,
            ]
        )
    )


if __name__ == "__main__":
    main()
