#Peyton Baker
import math
# this function takes a number used for a radius and returns the area of each biscuit
def cutter_area(r: int)-> float:
    r_area = (math.pi* (r**2))
    return r_area
#this funciton takes in width, length, and radius and returns the amount of biscuits possible
def biscuit_count(w:float, l: float, r:int) -> int: 
    d_area =(w*l)
    biscuits = int(d_area//cutter_area(r))
    return biscuits
#This function takes the length, width, and radius of 
def main():
    w = float(input("What is the width of your dough in inches? "))
    l = float(input("What is the length of your dough in inches? "))
    r = float(input("What is the radius of your biscuit cutter in inches? "))
    
    print (f"You have enough dough to make",(biscuit_count(w,l,r)), end="")
    print (" biscuits that are,",cutter_area(r), "inches")
    
main()

