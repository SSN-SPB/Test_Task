# https://www.codewars.com/kata/5544c7a5cb454edb3c000047/train/python
# passed partly
def bouncing_ball(h, bounce, window):
    if h < window:
        return -1
    count = 1
    h = h * bounce
    while h > window:
        h = h * bounce
        if h == window:
            count += 1
        else:
            count += 2
    return count


def main():
    assert bouncing_ball(2, 0.5, 1) == 1
    assert bouncing_ball(3, 0.66, 1.5) == 3
    assert bouncing_ball(30, 0.66, 1.5) == 15


if __name__ == "__main__":
    main()


# optimized version
# def bouncing_ball(h, bounce, window):
#     if h <= window or not 0 < bounce < 1:
#         return -1
#
#     count = 1
#
#     while True:
#         h *= bounce
#
#         if h <= window:
#             break
#
#         count += 2
#
#     return count
