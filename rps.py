
# input: player move
# action: is this a legal move?
# return: True if a legal move, False if not
def is_legal_move(move:str) -> bool:
    return move == "rock" or move == "paper" or move == "scissors"

# input: which player number is it?
# action: keep asking for a move until they give us a legal one
# return: the player's move
def get_move(player_num:int) -> str:
    move = "bad input" #start with a bad value
    while not is_legal_move(move):
        move = input(f"Enter player {player_num}'s move: ").lower()
    return move

# input: player 1 and player 2's moves
# action: print the winner of the game
# return: nothing
def print_winner(p1:str, p2:str) -> None:
    if p1 == p2:
        print("Tie Game")
    elif (p1 == "rock" and p2 == "scissors"
          or p1 == "paper" and p2 == "rock"
          or p1 == "scissors" and p2 == "paper"):
        print("Player 1 wins!")
    else:
        print("Player 2 wins!")

def main():
    p1 = get_move(1)
    p2 = get_move(2)
    print_winner(p1, p2)
    
   # print_winner(get_move(1), get_move(2))
    
    
    
main()