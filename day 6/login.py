gmail = "admin@gmail.com"

password = "1234"

usergmail = input("Enter the gmail : ")

userpass = input("Enter your password : ")

if usergmail== gmail :
    if password==userpass :
        print("login successfully")
    else :
        print("invalid password")


else :
    print("gmail not found ")