"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    if board == initial_state():
        return X
    if terminal(board):
        return
    
    xcount = 0
    ocount = 0

    for i in range(3):
        for j in board[i]:
            if j == "X":
                xcount += 1
            elif j == "O":
                ocount += 1

    if xcount > ocount:
        return O
    else:
        return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    if terminal(board):
        return set()
    
    action = set()
    for i in range(3):
        for idx,j in enumerate(board[i]):
            if j == EMPTY:
                action.add((i, idx))
    return action



def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    new_board = copy.deepcopy(board)
    i, j = action
    if new_board[action[0]][action[1]] != EMPTY or i < 0 or j < 0 or i >2 or j > 2:
        raise ValueError
    new_board[action[0]][action[1]] = player(board)
    return new_board
    


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    LINES = [
        #col
        [(0,0),(0,1),(0,2)],[(1,0),(1,1),(1,2)],[(2,0),(2,1),(2,2)],
        #row
        [(0,0),(1,0),(2,0)],[(0,1),(1,1),(2,1)],[(0,2),(1,2),(2,2)],
        #dig
        [(0,0),(1,1),(2,2)],[(0,2),(1,1),(2,0)],
    ]
    for line in LINES:
        a,b,c = line
        v = board[a[0]][a[1]]
        if v is not EMPTY and v == board[b[0]][b[1]] == board[c[0]][c[1]]:
            return v
    return None

    
def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None :
        return True
    return not any(cell is EMPTY for row in board for cell in row)

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if terminal(board):
        if winner(board) == "X":
            return 1
        elif winner(board) == "O":
            return -1
        return 0
def min_value(board):
    if terminal(board): return utility(board)
    v = math.inf
    for a in actions(board):
        v = min(v,max_value(result(board, a)))
        if v == -1:
            break
    return v
def max_value(board):
    if terminal(board): return utility(board)
    v = -math.inf
    for a in actions(board):
        v = max(v, min_value(result(board, a)))
        if v == 1:
            break
    return v
def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    turn = player(board)
    if turn == X:
        best_score = -math.inf
        best_action = None
        for a in actions(board):
            score = min_value(result(board, a))
            if score > best_score:
                best_score, best_action = score, a
        return best_action
    else:
        best_score = math.inf
        best_action = None
        for a in actions(board):
            score = max_value(result(board, a))
            if score < best_score:
                best_score, best_action = score, a
        return best_action
   


    
    
