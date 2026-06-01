#determine winner of Rock Paper Scissors game
#usinglogical operators nesting (see nested version for alternative)

def main():
    p1 = input("What is Player 1's move? ").lower()
    p2 = input("What is Player 2's move? ").lower()
    
    if p1 == p2:
        print("Tie game")
        
    elif (p1 == "rock" and p2 == "scissors"
        or p1 == "scissors" and p2 == "paper"
        or p1 == "paper" and p2 == "rock"):
      print("Player 1 wins!")
    else: #all other possible combinations means player 2 wins
        print ("Player 2 wins!")
        
main()