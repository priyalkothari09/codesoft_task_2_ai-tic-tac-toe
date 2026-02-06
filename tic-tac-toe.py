def print_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner(board, player):
    win_conditions = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def is_draw(board):
    return " " not in board

def human_move(board):
    while True:
        move = int(input("Choose position (0-8): "))
        if board[move] == " ":
            board[move] = "X"
            break
        else:
            print("Position already taken!")

def minimax(board, is_maximizing):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -100
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = 100
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def ai_move(board):
    best_score = -100
    best_move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = "O"

board = [" " for _ in range(9)]

print("Tic-Tac-Toe AI 🤖")
print("You are X | AI is O")

while True:
    print_board(board)
    human_move(board)

    if check_winner(board, "X"):
        print_board(board)
        print("🎉 You win!")
        break

    if is_draw(board):
        print_board(board)
        print("🤝 It's a draw!")
        break

    ai_move(board)

    if check_winner(board, "O"):
        print_board(board)
        print("🤖 AI wins!")
        break
