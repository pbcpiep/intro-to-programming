from typing import List

#input: none
#action:collect mamy pets names from user
#reutrn: list of pet names
def collect_pet_names() -> List[str]:
    num = int(input("How many pets do you have? "))
    pets = []
    for i in range (0, num):
        name = input(f"What is pet name number {i+1}? ")
        pets.append(name) # add to the end of the list we already started    
    return pets #note: return entire list, no index involved

#input: a list of strings
#action: print the list
#return: none

def print_names(names: List[str]) -> None:
    for i in range(0, len(names)):
        print(f"Pet number {i+1} is named {names[i]}")
    
list_that_is_returned = collect_pet_names()
print(list_that_is_returned)
# as a one liner
print_names(collect_pet_names()) #exectues inside to outside
