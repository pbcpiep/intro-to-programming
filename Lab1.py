def main():
    
    first = int(input("Please type a number "))
    second = int(input("Please type a number "))
    third = int(input("Please type a number "))
           
    mean = float(first+second+third)/3
    print(f"The average of {first}, {second},", end ="")
    print(f" and {third} is {mean}")
main()