def main():
    purchase = float(input("Please enter your purchase total: "))
    sales_tax = float(.07375*purchase)
    total= float(purchase+sales_tax)
    print(f"For a purchase of ${purchase}, you will have a sales tax of ", end="")
    print(f"${sales_tax} for a total of ${total}")
    
main()