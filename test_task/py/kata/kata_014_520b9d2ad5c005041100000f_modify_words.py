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


# best practice
#     lst = text.split()
#     return ' '.join( [word[1:] + word[:1] + 'ay' if word.isalpha() else word for word in lst])
#     or
#     return " ".join(x[1:] + x[0] + "ay" if x.isalnum() else x for x in text.split())

# clever practice via re
# import re
#
# def pig_it(text):
#     return re.sub(r'([a-z])([a-z]*)', r'\2\1ay', text, flags=re.I)
