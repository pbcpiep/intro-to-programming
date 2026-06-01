from typing import List
#write a function that takes a list in numbers that
#input: a list of strings that might contain a target value,
#also a target String that we're looking for
#action: try to locate the target n the list
#return: the index where we found the target, or -1 if we didn't find it
def find_item(my_list: List[str], target: str) -> int:
    n= int(input("How many numbers would you like to hold? "))
    b=[]
    for i in range(0, len(my_list)):
        if (my_list[i]< my_list[i+1]) and (my_list[i+1] > my_list[i+1]) :
            return "my_list[i+1] is the largest"
        
        if my_list[i] == target:
            return "We found the target" #we found it!
    
    # if we make it to here, we never found the target
    return "We did not find the target:\ "  #indiciate target was not found

    #demonstrat
def main():
    
    print(f"Searching for max returns: {find_item(b, 'MAX')}")
    print()
main()
  # print(f"Searching for Jul returns: {find_item(example_list, 'Jul')}")



