
# input: player move
# action: is this a legal move?
# return: True if a legal move, False if not
def is_legal_move(move:int) -> bool:
    return move == "even" or move == "odd"

# input: which player number is it?
# action: keep asking for a move until they give us a legal one
# return: the player's move
def get_move(player_num:int) -> int:
    move = "bad input" #start with a bad value
    while not is_legal_move(move):
        move = input(f"Enter player {player_num}'s number ").lower()
    return move

# input: player 1 and player 2's moves
# action: print the winner of the game
# return: nothing
def print_winner(p1:int, p2:int) -> None:
    sum = p1 + p2
    
    if (sum % 2 == 0) and (p1%2 ==0):
        print("Player 1 wins!")
    elif sum % 2 !=0 and p1%2 ==0:
        print("Player 2 wins")
    else:
        print("how")
    #elif (p1 == "rock" and p2 == "scissors"
     #     or p1 == "paper" and p2 == "rock"
      #    or p1 == "scissors" and p2 == "paper"):
       # print("Player 1 wins!")
    #else:
     #   print("Player 2 wins!")

def main():
    p1 = get_move(1)
    p2 = get_move(2)
    print_winner(p1, p2)
    
   # print_winner(get_move(1), get_move(2))
    
    
    
main()
