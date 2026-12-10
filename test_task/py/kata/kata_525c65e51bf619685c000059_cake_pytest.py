# https://www.codewars.com/kata/525c65e51bf619685c000059/train/python
import pytest

from kata_525c65e51bf619685c000059_cake_dictionaries import cakes
from kata_testdata import CAKE_TEST_DATA


@pytest.mark.parametrize("recipe1, available1, expected", CAKE_TEST_DATA)
def test_cake_recipe(recipe1, available1, expected):
    print(cakes(recipe1, available1))
    assert cakes(recipe1, available1) == expected
