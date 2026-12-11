# Jump Statements in Python
# 1. Break Statement: The break statement is used to exit a loop but not from the entire program.
# 2. Continue Statement: The continue statement is used to skip the current iteration of a loop and move on to the next iteration.
# 3. Exit Statement: The exit statement is used to terminate the entire program or script.

# Normal loop
i = 0
while i < 10:
    i += 1
    print (i)
print("Out of loop")

print("*" * 100)

# Break statement
print(f"This example demonstrates the break statement in a loop.")
p = 0
while p < 10:
    p += 1
    if p == 5:
        break
        print("Terminating the loop as p is equal to 5.")
    print(p)
print("Out of loop")

print("*" * 100)

# Continue statement
print(f"This example demonstrates the continue statement in a loop.")
q = 0
while q < 10:
    q += 1
    if q == 7:
        continue
        print("Skipping the iteration as q is equal to 7.")
    print(q)
print("Out of loop")

print("*" * 100)

# Exit statement
z = 0
while z < 10:
    z += 1
    if z == 5:
        print("Terminating the entire program as z is equal to 5.")
        exit()
    print(z)
print("Out of loop")