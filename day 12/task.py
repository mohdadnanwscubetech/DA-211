
li = []


def add() :

        name = input("Enter the name : ")
        age = input("Enter the age : ")

        data = {
            "name" : name ,
            "age" : age
        }

        li.append(data)

        print(li)


def view() :
        if len(li)>0 : 
            for person in li :
                print(f"Name {person['name']} Age : {person['age']} ")
        else :
            print("no record found")        


while True :

    choice = input("""1.add
2.view
3.exit """)
    
    if choice=="1" :

        add()


    elif choice=="2":
        view()
    elif choice=="3" :
        print("Thank you for using ")
        break
    else :
        print("invalid choice")