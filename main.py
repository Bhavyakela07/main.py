def printBoard(xState, zState):
    board = []
    for i in range(9):
        if xState[i] == 1:
            board.append('X')
        elif zState[i] == 1:
            board.append('O')
        else:
            board.append(str(i))

    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--|---|--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--|---|--")
    print(f"{board[6]} | {board[7]} | {board[8]}")


def checkWin(xState, zState):
    wins = [
        [0, 1, 2],  # Row 1
        [3, 4, 5],  # Row 2
        [6, 7, 8],  # Row 3
        [0, 3, 6],  # Column 1
        [1, 4, 7],  # Column 2
        [2, 5, 8],  # Column 3
        [0, 4, 8],  # Diagonal 1
        [2, 4, 6]   # Diagonal 2
    ]

    for win in wins:
        # Check if all positions in a winning combination are filled by X
        if xState[win[0]] + xState[win[1]] + xState[win[2]] == 3:
            print("X wins! 🏆")
            return 1  # X wins

        # Check if all positions in a winning combination are filled by O
        if zState[win[0]] + zState[win[1]] + zState[win[2]] == 3:
            print("O wins! 🏆")
            return 0  # O wins

    return -1  # No winner yet


if __name__ == "__main__":
    xState = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    zState = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    turn = 1  # 1 for X, 0 for O

    print("Welcome to Tic Tac Toe!")
    while True:
        printBoard(xState, zState)

        if turn == 1:
            print("X's turn")
            value = int(input("Please enter a value from 0–8: "))
            if xState[value] == 0 and zState[value] == 0:
                xState[value] = 1
                turn = 0
            else:
                print("Spot already taken! Try again.")
                continue
        else:
            print("O's turn")
            value = int(input("Please enter a value from 0–8: "))
            if xState[value] == 0 and zState[value] == 0:
                zState[value] = 1
                turn = 1
            else:
                print("Spot already taken! Try again.")
                continue

        winner = checkWin(xState, zState)
        if winner != -1:
            printBoard(xState, zState)
            print("Match Over!")
            break