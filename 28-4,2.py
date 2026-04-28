#electricity program
no_of_units = float(input("Enter number of units consumed: "))
bill = 50 
if no_of_units<=100:
    bill += no_of_units*1.5
elif no_of_units<=200:
    bill += 1.5*100 + (no_of_units-100)*3.5
elif no_of_units>200:
    bill += 1.5*100 + 3.5*100 + (no_of_units-200)*5
if bill>2000:
    bill = bill + 0.1*bill
print("Total bill: ",bill)