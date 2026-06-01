x = 1
y = 5
while x < 100 and y > 0:
    x = x * y
    if x % 2 == 1:
        print(f“Odd: {x} “, end=“”)
        y -= 1
    else:
        print(y)
        x = x // y
        y -= 1
#        
#TABLE:#we###
        y
x	1
x	5
x	
x
x
x
x
x