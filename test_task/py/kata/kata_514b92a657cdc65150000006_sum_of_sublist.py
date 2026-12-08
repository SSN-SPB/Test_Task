# https://www.codewars.com/kata/514b92a657cdc65150000006/train/python


def solution(number):
    # result = 0
    # for x in range(0, number):
    #     if x % 3 == 0 or x % 5 == 0:
    #         result +=x
    # return result
    return sum(x for x in range(number) if x % 3 == 0 or x % 5 == 0)


def main():
    assert solution(4) == 3
    assert solution(3) == 0
    assert solution(-3) == 0
    assert solution(20) == 78
    assert solution(0) == 0


if __name__ == "__main__":
    main()
