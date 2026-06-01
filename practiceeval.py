x =1
a = 2
while a < x:
    print(f"{x} ", end="")
    x = x - 1
    if x % 2 == 0:
        print(x)
        print(f"{a}", end="")
    print("done")
2<6
output1: 6
x= 5
5%2 != 0
ouput1full: 6
 
2<5
output2: 5
x=4
4%2 ==0
ouput2full: 5 2

2<4
output3: 4
x= 3
3%2 != 0
ouput3full: 4 


2<3
output4: 3
x=2
2%2 ==0
ouput4full: 3 2 

2!<2
output2: done
#x=4
#4%2 ==0
ouput1full: done
