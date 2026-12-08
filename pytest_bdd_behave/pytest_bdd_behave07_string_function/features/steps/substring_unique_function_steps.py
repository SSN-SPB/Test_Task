import ast

from behave import given, then, when
from pytest_bdd_behave.pytest_bdd_behave07_string_function.string_function import (
    find_uniq,
)


@given("the list of strings {a}")
def step_given_tested_list(context, a):
    print(f"The input data is {a}")
    context.a = ast.literal_eval(a)


@when("analyze the list")
def step_analyze_string(contex):
    contex.result = find_uniq(contex.a)


@then("the element is '{expected}'")
def step_check_result(context, expected):
    assert context.result == expected


# Debug version
# @when('analyze the list')
# def step_analyze_string(context):
#     print(f"\nDEBUG input type: {type(context.a)}")
#     print(f"DEBUG input: {context.a!r}")
#
#     context.result = find_uniq(context.a)
#
#     print(f"DEBUG result type: {type(context.result)}")
#     print(f"DEBUG result: {context.result!r}")
#
#
# @then("the element is '{expected}'")
# def step_check_result(context, expected):
#     print(f"\nDEBUG expected: {expected!r}")
#     assert context.result == expected
