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
list_strings = [
    "gooseberry",
    "apple",
    "Orange",
    "banana",
    "egg",
    "Cherry",
    "date",
    "elderberry",
]


def main():
    # below - sort by absolute value - [2, -37, 110, 111, 1121]
    print(sorted(list_int, key=abs))
    # below - convert all to lower and sort
    print(sorted(list_strings, key=str.lower))
    # below - convert all to Upper and sort
    print(sorted(list_strings, key=str.upper))
    # below - sort without converting
    assert sorted(list_strings) == [
        "Cherry",
        "Orange",
        "apple",
        "banana",
        "date",
        "egg",
        "elderberry",
        "gooseberry",
    ]

    print(sorted(list_strings, key=lambda x: x[1]))
    print(list_strings)


if __name__ == "__main__":
    main()
