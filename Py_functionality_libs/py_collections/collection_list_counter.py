# Counter is a subclass of dict that helps count hashable objects.
# It is an unordered collection where elements are stored
# as dictionary keys and their counts are stored as dictionary values.
# Important:
# 1 Counter can't have mutable elements e.g. lists, sets, dictionaries as keys.
# 2 Counter elements are stored in the order they are first encountered.
# 3 Counter elements values can't be negative,
#   if a value is set to zero or less, it will be removed from the counter.


from collections import Counter

list_a = ["a", "a1", "a2", "a", "a1", "a2", "a"]
list_b = ["a2", "a2", "a2", "a2", "a1", "a2", "a"]
expected_value_a = Counter(list_a)
expected_value_b = Counter(list_b)
difference = expected_value_a - expected_value_b


def main():
    print(expected_value_a["a1"])
    print(expected_value_a)
    print(expected_value_b)
    print(difference)
    assert expected_value_a == Counter({"a": 3, "a1": 2, "a2": 2})
    assert expected_value_b == Counter({"a2": 5, "a1": 1, "a": 1})
    assert difference == Counter({"a": 2, "a1": 1})
    assert expected_value_a["a1"] == 2
    assert expected_value_a["a3"] == 0
    # 3 Counter elements values can't be negative,
    # if a value is set to zero or less, it will be removed from the counter.
    # a2 = 2-5 = -3 < 0, so it will be removed from the counter.
    assert difference["a2"] == 0


if __name__ == "__main__":
    main()
