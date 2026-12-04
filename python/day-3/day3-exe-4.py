p1=int(input("Enter the marks of paper 1: "))
p2=int(input("Enter the marks of paper 2: "))
p3=int(input("Enter the marks of paper 3: "))
if p1 >= 60:
    if p2 >= 60:
        if p3 >= 60:
            print("You have passed the exam.")
else:
    print("You have failed the exam.")
if p1 < 60 or p2 < 60 or p3 < 60:
    print("You have failed because")   
    if p1 < 60:
        print("Paper-1 result is", p1, "and below 60")
    if p2 < 60:
        print("Paper-2 result is", p2, "and below 60")
    if p3 < 60:
        print("Paper-3 result is", p3, "and below 60")
else:
    print("You have passed the exam.")
