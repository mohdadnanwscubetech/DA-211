# def show() :

#     print("hello")
#     show()



# show()



# def show(num) :

#     print(num)

#     if  num <=1:
#         return 
#     else :
#         show(num-1)


# show(5)        



# def fact(num) :

#     if num<=1 :
#         return num
#     else :
#        return num*fact(num-1)
    
# print(fact(5))    



def fibbo(num) :


    if num<=1 :
        return num
    else :

        return fibbo(num-1) + fibbo(num-2)



print(fibbo(6))        