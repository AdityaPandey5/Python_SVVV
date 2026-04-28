#discount program
amount = int(input("Enter the amount: "))
premium = input("Are the customer a premium customer? (yes/no): ")
if amount >= 5000:
    amount = amount * 0.8
elif amount >= 3000:    
    amount = amount * 0.9


if premium == "yes":
        amount = amount * 0.95
print("The final amount is: ", amount)