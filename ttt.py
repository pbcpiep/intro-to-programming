from typing import List
def check_win(board: List[List[str]], target:str) -> bool:
    return check_diag(board, target) or check_hor(board, target) or check_ver(board, target)
#input: a 3x3 2D list represengintg the board, and the player(x or o)
def check_diag(board: List[List[str]], target: str) -> bool:
    return(
    (board[0][0] == target and board[1][1] == target and board [2][2] == target)
    or
    (board[0][2] == target and board[1][1] == target and board[2][0] == target))
def check_hor(board: List[List[str]], target: str) -> bool:
    return (
    (board[0][0] == target and board[0][1] == target and board[0][2] == target)
    or
    (board[1][0] == target and board[1][1] == target and board[1][2] == target)
    or 
    (board[2][0] == target and board[2][1] == target and board[2][2] == target)
)
def check_ver(board: List[list[str]], target: str) -> bool:
    win = False
    for col in range(0,3):
        win = True # start out optimistic for each column...
        for row in range(0,3):
            if board[row][col] != target:
                win = False
        if win:
            return win
    return False 
    
def count(board: List[List[str]], target: str) -> int:
    total = 0
    for row in board:
        for c in row:
            if c == target:
                total+=1
    return total
def print_status(board: List[List[str]]) -> None:
    xcount = count(board, "X")
    ocount = count(board, "O")
    bcount= count(board, " ")
    xwin = check_win(board, "X")
    owin = check_win(board, "O")
    
    if xcount < ocount or (xwin and ocount == xcount):
        print("Illegal board state: Too many O moves")
    elif xcount > ocount+1 or (owin and ocount+1 == xcount):
        print("Illegal board state: Too many X moves")
    elif xwin and owin:
       print("Illegal board state: Game  countinued after there was a winner")
    elif xwin:
        print("X wins!")
    elif owin:
        print("O wins!")
    elif bcount > 0:
        print("incomplete game")
    else:
        print("Cat's Eye")
        
        
    
# board = [["X", "O", " "],
 #   ["O", "X". " "],
  #  ["X", "O", "X"]]
          
board = [['X', 'O', ' '],
 ['O', 'X', ' '],
 ['X', 'O', 'X']]        
print_status(board)        
