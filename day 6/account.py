account_no = "1234567890"
pin = "1234"

useracountno = input("Enter the no : ")

userpin = input("Enter pin : ")


if account_no==useracountno :

    if userpin==pin :
        print("now u can access your account")
    else :
        print("invalid pin")
else :
    print("invalid acount no ")        