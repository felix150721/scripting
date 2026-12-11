# Nested Loop in Python
# Tip: In nested loops, the inner loop completes all its iterations for each iteration of the outer loop. This means that for every single iteration of the outer loop, the inner loop will run completely from start to finish.

i = 1
while i <= 5:
    j = 1
    while j <= 5:
#        print("*") 
        print("*", end=" ") # We use end=" " to print stars in the same line with a space in between
        j += 1
    i += 1
    print()  # Move to the next line after each row of stars
print("Nested loop completed.")


i = 1
while i <= 5:
    j = 1
    while j <= i:
#        print("*") 
        print("*", end=" ") # We use end=" " to print stars in the same line with a space in between
        j += 1
    i += 1
    print()  # Move to the next line after each row of stars
print("Nested loop completed.")