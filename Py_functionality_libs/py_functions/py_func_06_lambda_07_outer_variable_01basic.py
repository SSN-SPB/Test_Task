# https://docs.python.org/3/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result
# this is because the lambda functions are capturing the variable
# x by reference, not by value. When the lambda is called, it uses
# the current value of x, which is 4 after the loop completes.
# To fix this, you can use a default argument in
# the lambda to capture the current value of x at each iteration.

import logging

logging.basicConfig(
    level=logging.INFO,
    format="\t%(levelname)s\t%(filename)s:%(lineno)d - %(asctime)s - %(message)s",
)
logger = logging.getLogger(__name__)


def main():
    square_list = []
    square_list2 = []
    for x in range(5):
        square_list.append(lambda: x**2)
        square_list2.append(lambda i=x: i**2)
    print(square_list[2]())
    logger.info(f"result of outer lambda is {square_list[2]()}")
    logger.info(f"result of inner value in lambda is {square_list2[2]()}")


if __name__ == "__main__":
    main()
