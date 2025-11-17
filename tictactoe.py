board = {1: ' ', 2: ' ', 3: ' ',
         4: ' ', 5: ' ', 6: ' ',
         7: ' ', 8: ' ', 9: ' '}

board_keys = list(board.keys())


def display_board(board):
    print(board[1] + "|" + board[2] + "|" + board[3])
    print("-+-+-")
    print(board[4] + "|" + board[5] + "|" + board[6])
    print("-+-+-")
    print(board[7] + "|" + board[8] + "|" + board[9])


def game():
    turn = 'X'
    count = 0

    for i in range(9):
        display_board(board)
        print("It's", turn, "turn.")

        place = int(input("Choose a position (1-9): "))

        if board[place] == ' ':
            board[place] = turn
            count += 1
        else:
            print("That place is already filled. Try again.\n")
            continue

        
        if count >= 5:
            if board[1] == board[2] == board[3] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[4] == board[5] == board[6] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[7] == board[8] == board[9] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[1] == board[4] == board[7] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[2] == board[5] == board[8] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[3] == board[6] == board[9] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[1] == board[5] == board[9] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break
            elif board[3] == board[5] == board[7] != ' ':
                display_board(board)
                print("GAME OVER!")
                print(turn, "won!")
                break

        
        if count == 9:
            display_board(board)
            print("GAME OVER! It's a draw!")
            break

       
        turn = 'O' if turn == 'X' else 'X'

    restart = input("Play again? (y/n): ")
    if restart.lower() == "y":
        for key in board_keys:
            board[key] = ' '
        game()


if __name__ == "__main__":
    game()
