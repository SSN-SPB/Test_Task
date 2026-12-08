from behave import given, then, when
from pytest_bdd_behave.pytest_bdd_behave07_string_function.string_function import (
    is_isogram,
)


@given('the tested string is "{a}"')
def step_given_tested_list(contex, a):
    contex.a = a


@when("calculating value")
def step_analyze_string(contex):
    contex.result = is_isogram(contex.a)


@then("the result is {expected}")
def step_then_result_is(contex, expected):
    # assert contex.result == expected
    expected_result = expected.lower() == "true"

    assert contex.result == expected_result
