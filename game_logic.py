EMPTY = " "
PLAYER_X = "X"
PLAYER_O = "O"


def create_board():
    return [[EMPTY for _ in range(3)] for _ in range(3)]


def get_available_moves(board):
    moves = []
    for row in range(3):
        for col in range(3):
            if board[row][col] == EMPTY:
                moves.append((row, col))
    return moves


def is_valid_move(board, row, col):
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == EMPTY


def make_move(board, row, col, player):
    if is_valid_move(board, row, col):
        board[row][col] = player
        return True
    return False


def check_winner(board):
    for row in range(3):
        if board[row][0] != EMPTY and board[row][0] == board[row][1] == board[row][2]:
            return board[row][0]

    for col in range(3):
        if board[0][col] != EMPTY and board[0][col] == board[1][col] == board[2][col]:
            return board[0][col]

    if board[0][0] != EMPTY and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]

    if board[0][2] != EMPTY and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    return None


def is_board_full(board):
    for row in range(3):
        for col in range(3):
            if board[row][col] == EMPTY:
                return False
    return True


def is_terminal(board):
    return check_winner(board) is not None or is_board_full(board)


def evaluate_terminal(board, ai_player, human_player, depth=0):
    winner = check_winner(board)
    if winner == ai_player:
        return 10 - depth
    if winner == human_player:
        return -10 + depth
    return 0