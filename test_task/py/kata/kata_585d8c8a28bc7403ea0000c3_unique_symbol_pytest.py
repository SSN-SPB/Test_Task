# https://www.codewars.com/kata/585d8c8a28bc7403ea0000c3/train/python
import pytest

CHECKING_LIST = [
    ([ 'Aa', 'aaa', 'aaaaa', 'BbBb', 'Aaaa', 'AaAaAa', 'a' ], 'BbBb'),
    ([ 'silvia', 'vasili', 'victor' ], 'victor'),
    (['a', 'r', 'r', 'r'], 'a')
]


def find_uniq(arr):
    a = set(arr[0].lower().strip())
    b = set(arr[1].lower().strip())
    c = set(arr[2].lower().strip())

    reference = sorted(b if c == b else a)

    for x in arr:
        if sorted(set(x.lower().strip())) != reference:
            return x


@pytest.mark.parametrize("tested_list, expected_value", CHECKING_LIST)
def test_unique_string(tested_list, expected_value):
    result = find_uniq(tested_list)
    assert result == expected_value
