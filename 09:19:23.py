#determine winner of Rock Paper Scissors game
#using nesting (see logical operator version for alternative)

def main():
    p1 = input("What is Player 1's move? ").lower()
    p2 = input("What is Player 2's move? ").lower()
    
    if p1 == "rock":
        if p2 == "paper":
            print("Player 2 wins!")
        elif p2 == "scissors":
            print("Player 1 wins!")
        else : #Player 2 must be rock
            print("Tie game!")
            
    elif p1 == "paper":
        if p2 == "rock":
            print("Player 1 wins!")
        elif p2 =="scissors":
            print("Player 2 wins!")
        else: # Player 2 must be paper
            print("Tie game!")
            
    else:
        if p2 == "rock":
            print("Player 2 wins!")
        elif p2 == "paper":
            print("Player 1 wins!")
      #  else: #Player 2 must be scissors"
       #     print("Tie game!")
    
        elif (p2 != ("scissors" or "rock" or "paper")):
            print("invalid move")
        else:
            print ("bruh who cares")
main()