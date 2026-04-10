correct_username_ebg = "admin"
correct_password_ebg = "1234"
attempts_ebg = 0

while attempts_ebg < 3:
    userName_ebg = input("Enter username: ")
    password_ebg = input("Enter password: ")
    
    if userName_ebg == correct_username_ebg and password_ebg == correct_password_ebg:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts_ebg += 1

if attempts_ebg == 3:
    print("Account Locked")
