def main():
    grade =float(input("What is your grade in class?"))
    if grade >= 90:
        print("You have an A!")
    elif 90> grade >=80:
        print("You have a B!")
    elif 80> grade >=71:
        print("You have a B!")
    elif 70>= grade >60:
        print("you have a C!")
    elif 60>= grade > 50:
        print("you have D")
    else:
        print("you have an F")
main()