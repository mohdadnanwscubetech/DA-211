num = int(input("Enter the number :  "))


if num<=1 :
    print(num , " is not prime number ")
elif num==2 :
    print(num  , " is a prime number ")

else :


    for v in range(2 , num) :

        if num%v==0 :
            print(num , " is not prime number ")
            break


    else :
         print(num  , " is a prime number ") 

