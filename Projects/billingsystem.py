items = []



def add() :

    name = input("Enter the name : ")
    price = float(input("Enter the price : "))
    qty = int(input("Enter the quantity : "))


    items.append({
        "name" : name , 
        "price" : price ,
        "qty" : qty
    })

    print(name , " is added successfully ")

    print(items)


def view() :

    for i in items :
        print(f"Name : {i["name"]}  Price : {i["price"]}  Quatity : {i["qty"]}   item total : {i["price"]*i["qty"]}")


def subtotal() :

    total = 0

    for i in items :

        total+=i["price"] * i["qty"]


    return total
 


def discount(subtotal) :

    discount = 0 


    if subtotal>=5000:
        discount = subtotal*0.20
    elif subtotal >= 3000 :
        discount = subtotal*0.15
    elif subtotal >=2000 :
        discount = subtotal*0.10
    else :
        discount = 0

    subtotal-=  discount

    return discount , subtotal                


def bill() :

    total = subtotal()

    dis = discount(total)[0]

    final = discount(total)[1]

    print("========================= Super market Bill ============================\n")

    view()

    print(f"\nSubtotal                                                          {total}")
    print(f"Discount                                                          {dis}")
    print(f"Final Total amount                                                {final}")


  
        



while True :

    choice = input("""1. add Product
2. Exit                   """)
    

    if choice=="1" :
        add()
    elif choice=="2" :
        bill()
        print("\n exiting....")
        break
    else : 
        print("invalid input ")