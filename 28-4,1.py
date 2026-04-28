#parking program
no_of_hrs = float(input("Hours spend: "))
bill = 0 
if no_of_hrs<=2:
    bill = no_of_hrs*100
elif no_of_hrs<=5:
    bill = 2*100 + (no_of_hrs-2)*50
elif no_of_hrs>5:
    bill = 2*100 + 3*50 + (no_of_hrs-5)*25
print("Total bill: ",bill)