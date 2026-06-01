# this function sets up the output with different variables to use it with
def print_list(words: list) -> None:
# If the length of the user's input is 1 or if it's the first index of the list,
# it just outputs it with a period
    if len(words) == 1:  
        print(words[0] + ".") 
    else:
        for i in range(len(words)):
            # if the length is 2 it just adds an and with a period
            if i == len(words) - 1 :
                print(f"and {words[i]}.")
            
            else:
                # any other inputs will add a comma and then keep looping through until it reaches the end 
                print(f"{words[i]}, ", end= "")
# this function asks for the next word and adds it to the list
# it then prints out what the current list is
def user_input(total_words: int) -> list:

    word_list = []
    
    for i in range(total_words):
        
        w = input("Enter the next word: ")
        word_list.append(w)
        print("The current list is: ")
        print_list(word_list)
        
    return word_list

#this function asks the user for the length of the list
#it then calls the user_input funciton to repeat for as long as the user inputed
def main():
    
    total_words = int(input("How many words will you supply? "))
    words = user_input(total_words)
    

    print("Goodbye")

main()