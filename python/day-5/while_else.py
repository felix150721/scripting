# Array in Python - colletion of items of same data type. 
# List in Python - collection of items of different data types. []
num1 = 10
num2 = 20
num3 = 30
num4 = 40
num5 = 50

fruitList = ["apple", "banana", "orange", "grape", "mango"] # List of strings
searchFruit = input("Enter the fruit name to search: ")


i = 0
while i < len(fruitList):
    if fruitList[i] == searchFruit:
        print(f"{searchFruit} is found.")
        break
    i += 1
else:
    print(f"{searchFruit} is not found.")
    print(f"Total number of fruits in the list is {len(fruitList)}.")