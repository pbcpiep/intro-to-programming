import random
def main():
    while True:
        strike = 6
        d= input("Would you like to play a game? (yes or no) ").lower()
        if d == "no":
            print("Goodbye")
            exit()
        elif d == "yes":
            print("You have 6 chances to guess the secret number")
            num = random.randint(1,100)
            print(num)
            while strike >0 :
                guess = int(input("Player: Guess a number between 1 and 100: "))
                if ((guess<1 or guess>100)):
                    strike = strike -1
                    print("You were supposed to enter a number between 1 and 100")
                    if strike >=1:
                        print(f"You have {strike} strikes left")
                    else:
                        print(f"You are out of strikes. The secret number was {num} You lose.")
                elif guess > num:
                    strike = strike - 1
                    print (f"Sorry, {guess} is too high")
                    #print(f"You have {strike} strikes left")
                    if strike >=1:
                        print(f"You have {strike} strikes left")
                    else:
                        print(f"You are out of strikes. The secret number was {num} You lose.")
                elif guess < num:
                    strike = strike - 1
                    print(f"Sorry {guess} is too low")
                   # print(f"You have {strike} strikes left")
                    if strike >=1:
                        print(f"You have {strike} strikes left")
                    else:
                        print(f"You are out of strikes. The secret number was {num} You lose.")
                        break
                else:
                    print(f"Correct! The secret number was {num}" )
                    break
            again = input("Do you want to play again? (yes or no) ").lower()
            if again == "no":
                print("goodbye")
                break
        else:
            print("Invalid, enter 'yes' or 'no' ")
            
main()
