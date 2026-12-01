# This script demonstrates the difference between eager and lazy evaluation
# in Python using lists and generators.


def calculate_square(x: int) -> int:
    print(f"Calculate square for {x}")
    return x * x


def main():
    # Eager evaluation - list
    list_comprehension = [calculate_square(y) for y in range(3)]
    # The list comprehension is evaluated eagerly,
    # meaning that all the squares are calculated
    # immediately when the list is created.
    # here, the function calculate_square is called for each value
    # in the range(3) and the results are stored in a list.
    # output the line above:
    # Calculate square for 0
    # Calculate square for 1
    # Calculate square for 2
    print("List is generated")
    print(f"List is {list_comprehension}")

    # Lazy evaluation - generator - saving the memory
    generated_comprehension = (calculate_square(y) for y in range(3))
    print("Generator is done")
    print(f"Generator is {generated_comprehension}")
    print(next(generated_comprehension))
    # output lines for the line above:
    # Calculate square for 0
    # 0
    print(next(generated_comprehension))
    print(next(generated_comprehension))


if __name__ == "__main__":
    main()
