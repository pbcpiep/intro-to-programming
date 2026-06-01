def main():
    
    pet = input("What type of pet do you have? ").lower()
    gender= input("What gender is your pet? ").lower()
    
    if pet == "dog" or pet == "cat":
        print(f"Your {pet} is a mammal and eats meat")
    elif pet == "fish" and gender == "male":
        print(f"Your {pet} has scales")
    elif pet == "fish":
        print(f"Your {pet} has scales and lays eggs")
    elif pet == "bird" and gender == "male": 
        print(f"Your {pet} lives in a cage,")
    elif pet == "bird":
        print("Your bird lays eggs")
    elif pet == "snake" and gender == "male":
        print (f"Your {pet} eats meat, has scales, lives in a cage")
    elif pet == "snake":
        print (f"Your {pet} eats meat, has scales, lives in a cage, and lays eggs")
    else:    
        print(f"Your {pet} is an omnivore, lives in a cage and a mammal")
    
    
    
main()