import logging

logging.basicConfig(
    level=logging.INFO, format=" line - %(lineno)d - %(message)s"
)
logger = logging.getLogger(__name__)


def delete_first_n_symbols(test_str: str, n: int) -> str:
    """Method removes the first n symbols from the string"""
    return test_str[n:]


def main():
    print(delete_first_n_symbols.__doc__)
    print(delete_first_n_symbols("abcde", 1))
    logger.info(delete_first_n_symbols("abcde", 3))
    assert delete_first_n_symbols("abcde", 1) == "bcde"


if __name__ == "__main__":
    main()
