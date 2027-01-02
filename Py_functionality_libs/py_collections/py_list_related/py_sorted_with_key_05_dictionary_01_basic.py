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
    {"name": "Name11", "age": 25},
    {"name": "Name12", "age": 35},
    {"name": "Name13", "age": 15},
    {"name": "Name14", "age": 25},
    {"name": "Name15", "age": 95},
]


def main():
    sorted_by_age_name = sorted(users, key=lambda x: (x["age"], x["name"]))
    assert sorted_by_age_name == [
        {"name": "Name13", "age": 15},
        {"name": "Name11", "age": 25},
        {"name": "Name14", "age": 25},
        {"name": "Name12", "age": 35},
        {"name": "Name15", "age": 95},
    ]
    print(sorted_by_age_name)


if __name__ == "__main__":
    main()
