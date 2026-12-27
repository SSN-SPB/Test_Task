# Counter is a subclass of dict that helps count hashable objects.
# It is an unordered collection where elements are stored
# as dictionary keys and their counts are stored as dictionary values.

from collections import Counter

list_a = ["a", "a1", "a2", "a", "a1", "a2", "a"]
expected_value = Counter(list_a)


def main():
    print(expected_value["a1"])
    print(expected_value)
    assert expected_value == Counter({'a': 3, 'a1': 2, 'a2': 2})
    assert expected_value["a1"] == 2
    assert expected_value["a3"] == 0


if __name__ == "__main__":
    main()
