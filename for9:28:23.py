#print out first 10 integers
print("1 through 10 on seprate lines")
for i in range(1,11) : # note we start at 1 and end one number before the 11
    print(i)
    
    
print("first 10 even numbers one per line")
for i in range(1,11): # we still want 10 things so this increases the amount changed each time but not how man
    print(i*2, end= " ")
print() # kick out a line break    

print("same thing but incrementing by 2 this time")
for i in range(2, 21, 2): # 2 is the first even number, stop at 20, jump by 2 each time
    print(i, end = " ")
print()

print("same thing but with a while loop")
i=2
while i <= 20:
    print(i, end = " ")
    i = i+ 2 # bump up i in prepreation for the nexy iteration
print()

print("counting down")
for i in range(10,0, -1): # start at 10, end before hitting 0, go down by 1 each time
    print(i, end = " ")
print()

n = int(input("How many integers would you like to add up?"))

#first with a for loop
total = 0 # start this outside the loop, so far we haven't added anything yet
for i in range(1, n+1):
    total = total + i
print(f"Sum of the first {n} integers is {total}") # once the loop is done, we have our total

# the same thing with a while loop
total =0
i = 1
while i<= n:
    total = total +i
    i = i + 1
print(f"Our while loop ended up with a total of {total}")
