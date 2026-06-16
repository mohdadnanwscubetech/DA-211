# temp = float(input("Enter the value : "))


# if temp<=20 :
#     print("Cold") 
# elif temp <= 30 :
#     print("modrate") 
# else : 

# #     print("high")        

# n1 = 23 
# n2 = 5
# n3 =  8


# if n1>n2 and n1>n3 :

#     print("number one  grater then others ")

# elif n2>n1 and n2>n3 :
#     print("number two  grater then others ")

# else : 
#     print("number three  grater then others ")



balance = 10000

amount = float(input("enter amount : "))

if amount <= balance and amount>0 :

    balance-=  amount

    print(balance , " balance after withdraw")

else :

    print("insufficient balance or invalid amount ")    
