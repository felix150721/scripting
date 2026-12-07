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

import getpass
username=input("Enter username: ")
if username == "admin":
    password=getpass.getpass("Enter password: ")
    if password == "admin123":
        print("Admin login successful.")
    else:
        print("Invalid password.")
else:
    print("Invalid username.")
