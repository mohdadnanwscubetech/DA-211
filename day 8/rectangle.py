


# for i in range(3) :

#     for c in range(6) :
#         print("* " , end="")

#     print()    



# for v in range(5 , 0 , -1) :

#     for c in range(1 ,v+1):
#         print(c , end="")

#     print()    



# rows = 5

# for r in range(1,rows+1) :

#     for s in range(rows-r) :

#         print(" " , end="")


#     for star in range(r) :
#         print("*" , end="")

#     print()        



# rows = 5 

# for r in range(1, rows+1) :

#     for s in range(rows-r) :

#         print(" " , end="")


#     for star in range(r*2-1) :
#         print("*" , end="")

#     print()    

# for r in range(rows-1 , 0 , -1) :

#     for s in range(rows-r) :

#         print(" " , end="")


#     for star in range(r*2-1) :
#         print("*" , end="")

#     print()        


num = int(input("enter number "))

total = 0


for v in range(1, num) :
    if num%v==0 :
        total+=v

if total==num :
    print(num , " is perfect number")
else :
      print(num , " is not perfect number")          