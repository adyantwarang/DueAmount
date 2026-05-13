bill = int(input("Enter the bill amount: "))
payment = int(input("Enter payment: "))

if payment == bill: 
    print("\nNo change needed")
elif payment > bill: 
    change = payment - bill
    print("\nThe change is", change)
else: 
    cost = bill - payment
    print("\nYou need to pay", cost)