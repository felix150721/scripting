month=int(input("Enter the deadline month for your project: "))
week=int(input("Enter the deadline week for your project: "))
past_working_days=int(input("Enter the number of past working days: "))

total_limit_period = month * 30 + week * 7
remaining_working_days = total_limit_period - past_working_days

print(f"Total limit period in days are {total_limit_period} days for this project.")
print(f"Total remaining working days are {remaining_working_days} days as of now.")