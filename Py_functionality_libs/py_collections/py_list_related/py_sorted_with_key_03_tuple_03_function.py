# This code demonstrates sorted() function in Python.
# while the sorted() function returns a new sorted list
# without modifying the original list.
# Additionally, it shows how to use a custom sorting key to sort a list:
# str.lower	Case-insensitive strings	key=str.lower
# str.upper	Case-insensitive strings	key=str.upper
# len	    By length	                key=len
# abs	    By absolute value	        key=abs
# int	    By integer value	        key=int
# float	    By numeric value	        key=float
# bool	    False before True	        key=bool
# Custom    e.g. lambda                 lambda x: x[1] - sorting by 2nd element


list_int = [110, 2, 1121, -37, 111]
users = [
    ("Name11", 25),
    ("Name12", 35),
    ("Name13", 15),
    ("Name14", 25),
    ("Name15", 95),
]


def sort_by_element(n1: int, n2: int) -> None:
    return lambda x: (x[n1], x[n2])


def main():
    sorted_by_age_name = sorted(users, key=sort_by_element(1, 0))
    assert sorted_by_age_name == [
        ("Name13", 15),
        ("Name11", 25),
        ("Name14", 25),
        ("Name12", 35),
        ("Name15", 95),
    ]
    print(sorted_by_age_name)


if __name__ == "__main__":
    main()
