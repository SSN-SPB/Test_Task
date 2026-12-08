# https://www.codewars.com/kata/514b92a657cdc65150000006/train/python
import pytest


def solution(number):
    # result = 0
    # for x in range(0, number):
    #     if x % 3 == 0 or x % 5 == 0:
    #         result +=x
    # return result
    return sum(x for x in range(number) if x % 3 == 0 or x % 5 == 0)


EXPECTED_RESULTS = [
    (4, 3),
    (3, 0),
    (-3, 0),
    (20, 78),
    (0, 0),
]


@pytest.mark.parametrize("number, result", EXPECTED_RESULTS)
def test_count_filtered_sum(number, result):
    assert solution(number) == result
