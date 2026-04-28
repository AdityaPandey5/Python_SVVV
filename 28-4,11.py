#dynamic pricing
base = int(input("Enter the base price : "))
demand = input("Enter the demand (High/Low): ")
weekend = input("Is it a weekend ? (Yes/No): ")
if demand == 'High' and weekend == 'yes':
    base *= 1.3
elif demand == 'high':
    base *= 1.2
elif weekend == 'yes':
    base*=1.1
print("Final Price: ",base)
