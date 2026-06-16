balance = 5000

print("your current balance is : " , balance)

depositammount = float(input("Enter the deposit amount : "))


balance+=depositammount

print("balance after deposit : " , balance)

withdrawamount = float(input("Enter amount to be withdrawn: "))

balance-=withdrawamount

print("balance after withdraw : " , balance)

print(5/100*balance)

balance+=5/100*balance

print("your balance after bonus : " , balance)