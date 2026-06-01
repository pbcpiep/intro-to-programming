import random
throw = 0
currentScore= 301
endScore= 0
print("Begin - Score: 301")
while currentScore>endScore : # startScore:
    point = random.randint(0,20)
    throw = throw + 1
    if point == 0:
        print (f"Throw {throw} was a miss!")
    elif point<=currentScore:
        currentScore= currentScore- point     
        print (f"Throw {throw} hit the {point}, score is now {currentScore}")
    else:
        print (f"Throw {throw} hit the {point}, but score is only {currentScore}, so it doesn't count")
    #throw = throw + 1
print(f"The game is over after {throw} throws")