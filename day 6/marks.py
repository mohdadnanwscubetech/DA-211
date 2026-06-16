
sub1 = float(input("Enter the subject one marks "))
sub2 = float(input("Enter the subject two marks "))
sub3 = float(input("Enter the subject three marks "))


if sub1<=100 and sub2<=100 and sub3<=100 :
    
    total = sub3+sub2+sub1

    print("total marks gain : " , total)

    per = total * 100 /300

    print("percentage obtain : " , per)

    if per>=90 :
        print("Grade A ")
    elif per >=70 :
        print("Grade B ")
    elif per >=50 :
        print("Grade C")
    elif per >= 35 :
        print("Grade D")
    else :
        print("Fail")                


else :
    print("invalid subject marks ") 