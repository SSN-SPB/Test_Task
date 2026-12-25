# https://www.codewars.com/kata/520b9d2ad5c005041100000f/train/python

import logging

logging.basicConfig(level=logging.INFO, format="%(lineno)d - %(message)s")
logger = logging.getLogger(__name__)

TEXT_STRING = "Pig latin is cool !"


def pig_it(text):
    result = ""
    for x in list(text.split(" ")):
        interim = list(x)
        if x[0].isalnum():
            interim.append(interim.pop(0))
            interim.append("ay")
        result = result + "".join(interim) + " "
    return result.strip()


def main():
    logger.info(pig_it(TEXT_STRING))
    assert pig_it("Pig latin is cool") == "igPay atinlay siay oolcay"
    assert pig_it("Pig latin is cool !") == "igPay atinlay siay oolcay !"


if __name__ == "__main__":
    main()
