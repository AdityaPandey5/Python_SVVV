#password checking program
password = input("Enter password: ")

HasUpper = False
HasDigit = False
HasSymbol = False
HasLen = len(password)>=8
for i in password:
    if i.isupper