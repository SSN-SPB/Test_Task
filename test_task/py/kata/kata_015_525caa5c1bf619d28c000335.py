# https://www.codewars.com/kata/525caa5c1bf619d28c000335/train/python


board = [[0, 0, 1],
         [0, 1, 2],
         [1, 1, 0]]


def is_solved(board):
    v = [[], [], []]
    h = [[], [], []]
    d1 = []
    d2 = [board[2][0], board[1][1], board[0][2]]
    not_completed_indicator = False
    for x in range(0,len(board)):
        for y in range(0,len(board[x])):
            if board[x][y] == 0:
                not_completed_indicator = True

            v[y].append(board[x][y])
            h[x].append(board[x][y])
            if x == y:
                d1.append(board[x][y])

    print(f"d1 = {d1}")
    print(f"d2 = {d2}")
    for w in (h[0], h[1], h[2], v[0], v[1], v[2], d1, d2):
        if len(set(w)) == 1 and list(set(w))[0] != 0:
            return list(set(w))[0]
        elif len(set(w)) == 1 and list(set(w))[0] == 0:
            not_completed_indicator = True

    if not_completed_indicator:
        return -1
    else:
        return 0



def main():
    print(is_solved(board))


if __name__ == "__main__":
    main()