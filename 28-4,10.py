#Fraud transaction detection
amount = int(input("Enter the transaction amount: "))
location = input("Enter the location of transaction: ")
transactions = int(input("Enter the number of transactions in last 24 hours: "))
if amount > 50000 and location != 'India' and transactions > 3:
    print("Transaction is fraud")
else:
    print("Transaction is valid")