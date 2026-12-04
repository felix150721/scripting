# age=int(input("Enter your age: "))
# if age >= 18:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")

# num=int(input("Enter a number: "))
# if num % 2 == 0:
#     print("The number is even.")
# else:
#     print("The number is odd.")
# username=input("Enter your username: ")
# email=input("Enter your email: ")
# if username == "" or "@gmail.com" not in email:
#     print("Invalid username or email.")
# else:
#     print("Valid username and email.")


# score=int(input("Enter your score: "))
# if score >= 80:
#     print("You got an A grade.")
# elif score >= 70:
#     print("You got a B grade.")
# elif score >= 60:
#     print("You got a C grade.")
# elif score >= 50:
#     print("You got a D grade.")
# else:
#     print("You failed the exam.")

# coffee_bag=int(input("Enter the number of coffee bags: "))
# coffee_price=float(input("Enter the price of coffee per bag: "))
# if coffee_bag >= 100:
#     print("You get a 20% discount.")
#     discount = float(0.2 * coffee_bag * coffee_price)
# elif coffee_bag >= 80:
#     print("You get a 15% discount.")
#     discount = float(0.15 * coffee_bag * coffee_price)
# elif coffee_bag >= 50:
#     print("You get a 10% discount.")
#     discount = float(0.1 * coffee_bag * coffee_price)
# elif coffee_bag >= 30:
#     print("You get a 5% discount.")
#     discount = float(0.05 * coffee_bag * coffee_price)
# else:
#     print("You do not get any discount.")
#     discount = 0
# total_price=round(coffee_bag * coffee_price - discount, 2)
# print("Total price:", total_price)

# p1=int(input("Enter the marks of paper 1: "))
# p2=int(input("Enter the marks of paper 2: "))
# p3=int(input("Enter the marks of paper 3: "))
# if p1 >= 60:
#     if p2 >= 60:
#         if p3 >= 60:
#             print("You have passed the exam.")
# else:
#     print("You have failed the exam.")
# if p1 < 60 or p2 < 60 or p3 < 60:
#     print("You have failed because")   
#     if p1 < 60:
#         print("Paper-1 result is", p1, "and below 60")
#     if p2 < 60:
#         print("Paper-2 result is", p2, "and below 60")
#     if p3 < 60:
#         print("Paper-3 result is", p3, "and below 60")
# else:
#     print("You have passed the exam.")

# username=input("Enter username: ")
# password=input("Enter password: ")
# if username == "admin":
#     if password == "admin123":
#         print("Admin login successful.")
#     else:
#         print("Invalid password.")
# else:
#     if username == "guest":
#         if password == "guest123":
#             print("Guest login successful.")
#         else:
#             print("Invalid password.")
#     else:
#         print("Invalid Login")

# import datetime #Python built-in module to work with date and time
# first_name=input("Enter your first name: ")
# last_name=input("Enter your last name: ")
# age=int(input("Enter your age: "))
# birth_year=datetime.datetime.now().year - age
# print(f"My name is {first_name} {last_name} and I was born in {birth_year}.")

num=int(input("Enter desired four digit number: "))
thousand_digit=num//1000
hundred_digit=(num//100)%10
ten_digit=(num//10)%10
unit_digit=num%10

print(f"The thousand digit is {thousand_digit}")
print(f"The hundred digit is {hundred_digit}")
print(f"The ten digit is {ten_digit}")
print(f"The unit digit is {unit_digit}")
print(f"The sum of thousand digit and ten digit is {thousand_digit + ten_digit}")