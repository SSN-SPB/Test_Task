def is_isogram(string):
    for x in string.lower():
        if string.lower().count(x) > 1:
            return False
    return True