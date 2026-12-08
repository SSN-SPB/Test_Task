def is_isogram(string):
    for x in string.lower():
        if string.lower().count(x) > 1:
            return False
    return True


def find_uniq(arr):
    a = set(arr[0].lower().strip())
    b = set(arr[1].lower().strip())
    c = set(arr[2].lower().strip())

    reference = sorted(b if c == b else a)

    for x in arr:
        if sorted(set(x.lower().strip())) != reference:
            return x


print(repr(find_uniq(["Aa", "aaa", "aaaaa", "BbBb", "Aaaa", "AaAaAa", "a"])))
