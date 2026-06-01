def main():
    #step 1: create 2D list of 3 meals and 5 days
    menu = [["" for day in range(5)] for meal in range(3)]#store empty string in each spot
    
    #first index is meal, second index is day
    # Breakfast on Monday is 1st row, 1st col
    menu[0][0] ="Eggs"
    
    #dinner on thursday is 3rd row, 4th column
    menu[2][3] = "lasagna"
    
    # fetching value
    print(f"And for Dinner on Thursday is: {menu[2][3]}")
    
    # finish filling in the other Breakfasts
    print("For breakfast on monday we have:", f"{menu[0][0]}")
    
    menu[0][1] = "pancakes"
    menu[0][2] = "Waffles"
    menu[0][3] = "Cereal"
    menu[0][4] = "French Toast"
    
    print(menu[0])
    
    print("All breakfasts are: ")
    for brkfst in menu[0]:
        print(f"{brkfst}", end=" ")

    print()
    
    #fill out the rest of Monday
    menu[1][0] = "Burgers"
    menu[2][0] = "turkey"
    
    #there are multiple ways of getting just the Monday portion of the table
    print("Monday menu is: ")
    
    for mon in range(3):
        print(menu[mon][0])# [0[ as second index means it's monday
main()