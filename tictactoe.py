import math
import copy

X = "X"
O = "O"
EMPTY = None


# -------------------------------------------------
# INITIAL BOARD
# -------------------------------------------------
def initial_state():
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


# -------------------------------------------------
# WHOSE TURN
# -------------------------------------------------
def player(board):
    x = 0
    o = 0

    for row in board:
        for cell in row:
            if cell == X:
                x += 1
            elif cell == O:
                o += 1

    return X if x == o else O


# -------------------------------------------------
# POSSIBLE ACTIONS
# -------------------------------------------------
def actions(board):
    moves = set()

    for i in range(3):
        for j in range(3):
            if board[i][j] is EMPTY:
                moves.add((i, j))

    return moves


# -------------------------------------------------
# RESULTING BOARD AFTER MOVE
# -------------------------------------------------
def result(board, action):
    i, j = action

    if board[i][j] is not EMPTY:
        raise Exception("Invalid move")

    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)

    return new_board


# -------------------------------------------------
# CHECK WINNER
# -------------------------------------------------
def winner(board):

    lines = []

    # rows
    lines.extend(board)

    # columns
    for j in range(3):
        lines.append([board[0][j], board[1][j], board[2][j]])

    # diagonals
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] is not None and line.count(line[0]) == 3:
            return line[0]

    return None


# -------------------------------------------------
# TERMINAL STATE?
# -------------------------------------------------
def terminal(board):

    if winner(board) is not None:
        return True

    for row in board:
        if EMPTY in row:
            return False

    return True


# -------------------------------------------------
# UTILITY SCORE
# -------------------------------------------------
def utility(board):

    w = winner(board)

    if w == X:
        return 1
    elif w == O:
        return -1
    else:
        return 0


# -------------------------------------------------
# MINIMAX WITH ALPHA-BETA PRUNING
# -------------------------------------------------
def minimax(board):

    if terminal(board):
        return None

    turn = player(board)

    alpha = -math.inf
    beta = math.inf

    if turn == X:
        best_score = -math.inf
        best_move = None

        for action in actions(board):
            score = min_value(result(board, action), alpha, beta)

            if score > best_score:
                best_score = score
                best_move = action

            alpha = max(alpha, best_score)

        return best_move

    else:
        best_score = math.inf
        best_move = None

        for action in actions(board):
            score = max_value(result(board, action), alpha, beta)

            if score < best_score:
                best_score = score
                best_move = action

            beta = min(beta, best_score)

        return best_move


def max_value(board, alpha, beta):

    if terminal(board):
        return utility(board)

    v = -math.inf

    for action in actions(board):
        v = max(v, min_value(result(board, action), alpha, beta))

        alpha = max(alpha, v)

        # prune branch
        if alpha >= beta:
            break

    return v


def min_value(board, alpha, beta):

    if terminal(board):
        return utility(board)

    v = math.inf

    for action in actions(board):
        v = min(v, max_value(result(board, action), alpha, beta))

        beta = min(beta, v)

        # prune branch
        if beta <= alpha:
            break

    return v
