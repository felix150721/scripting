import datetime #Python built-in module to work with date and time
first_name=input("Enter your first name: ")
last_name=input("Enter your last name: ")
age=int(input("Enter your age: "))
birth_year=datetime.datetime.now().year - age
print(f"My name is {first_name} {last_name} and I was born in {birth_year}.")