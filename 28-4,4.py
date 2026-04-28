#login attempt
flag = 0
for i in range (3):
    password = input("Enter the password: ")

    if password == "123":
        print("Login Successful")
        flag = 1
        break
    else:
        print("wrong attempt")

if flag == 0:
    print("Account Locked")
