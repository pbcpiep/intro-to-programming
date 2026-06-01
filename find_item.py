#write a function that takes a list in numbers that
from typing import List
#input: a list of strings that might contain a target value,
#       also a target String that we're looking for
#action: try to locate the target n the list
#return: the index where we found the target, or -1 if we didn't find it

def find_item(my_list: List[str], target: str) -> int:
    
    for i in range(0, len(my_list)):
        if my_list[i] == target:
            return "We found the target" #we found it!
    # if we make it to here, we never found the target
    return "We did not find the target:\ "  #indiciate target was not found

#demonstrate
example_list =["Jan", "Feb", "Mar", "Apr"]
print(f"Searching for Mar returns: {find_item(example_list, 'Mar')}")
print(f"Searching for Jul returns: {find_item(example_list, 'Jul')}")

