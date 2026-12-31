# https://www.codewars.com/kata/52f677797c461daaf7000740/train/python

board = [6, 9, 21]


def solution(lst):
    while len(set(lst)) > 1:
        init = 0
        for x in range(init, len(lst)):
            if max(lst) > lst[x]:
                lst[lst.index(max(lst))] = max(lst) - lst[x]
                continue
    return sum(lst)


def main():
    print(solution(board))
    assert solution(board) == 9


if __name__ == "__main__":
    main()
