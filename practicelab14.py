from typing import List
#input:
#action: collect as many numbers as they want for the
def main():
    n= int(input("How many numbers would you like to hold? "))
    b=[]
    for i in range(0,n):
        s= float(input(f"What would you like for number {i+1} ? "))
        b.append(s)
    Sum = sum(b)
    print(f"The total is {Sum}")
    for i in range(0,n):
        c= float((b[i]/Sum)*100)
        print(f"{b[i]}, contributed {c}% to the total")
    
main()