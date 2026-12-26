# https://www.codewars.com/kata/525caa5c1bf619d28c000335/train/python


board = [[0, 0, 1],
         [0, 1, 2],
         [1, 1, 0]]


def is_solved(board):
    v0, v1, v2, d1 = [], [], [], [],
    d2 = [board[2][0], board[1][1], board[0][2]]
    not_completed_indicator = False
    for x in range(0,len(board)):
        for y in range(0,len(board[x])):
            # print(board[x])
            # print(f"set(board[x]) {set(board[x])}")
            if len(set(board[x])) == 1:
                if list(set(board[x]))[0] == 0:
                    not_completed_indicator = True
                else:
                    return list(set(board[x]))[0]
            if board[x][y] == 0:
                not_completed_indicator = True

            if y == 0:
                v0.append(board[x][y])
            if y == 1:
                v1.append(board[x][y])
            if y == 2:
                v2.append(board[x][y])
            if x == y:
                d1.append(board[x][y])

    print(f"v0 = {v0}")
    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"d1 = {d1}")
    print(f"d2 = {d2}")
    for w in (v0, v1, v2, d1, d2):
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