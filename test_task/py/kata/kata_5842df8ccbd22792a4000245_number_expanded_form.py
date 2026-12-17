# https://www.codewars.com/kata/5842df8ccbd22792a4000245/train/python


def expanded_form(num):
    interim_list = []

    for i, x in enumerate(str(num)[::-1]):
        if int(x) != 0:
            interim_list.insert(0, int(x) * 10**i)

    return " + ".join(str(x) for x in interim_list)


# best practice
# return " + ".join([str(int(d) * 10**p) for p, d in enumerate(str(num)[::-1]) if d != "0"][::-1])


def main():
    print(expanded_form(12))
    assert expanded_form(12) == "10 + 2"
    assert expanded_form(70304) == "70000 + 300 + 4"
    assert expanded_form(12) == "10 + 2"


if __name__ == "__main__":
    main()
