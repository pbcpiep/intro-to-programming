def main():
    
    pet = input("What type of pet do you have? ").lower()
    gender= input("What gender is your pet? ").lower()
    
    if pet == "cat" or pet == "dog" or pet == "hamster":
        print(f"Your {pet} is a mammal")
    elif pet == "cat" or pet == "dog" or pet == "snake":
        print(f"Your {pet} eats meat")
    elif pet == "hamster":
        print(f"Your {pet} is an omnivore")
    elif pet == "fish" or pet == "snake":
        print(f"Your {pet} has scales")
    elif pet == "birds" or pet == "hamster" or pet == "snake":
        print(f"Your {pet} lives in a cage")
    elif (pet == "birds" or pet == "fish" or pet == "snake")and (gender == "female"):
        print(f"Your {pet} lays eggs")
    else:
        print("invalid input")
    
    
    
    
main()