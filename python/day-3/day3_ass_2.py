# For trip - 1
t1_hours=int(input("Enter the hours taken for trip 1: "))
t1_minutes=int(input("Enter the minutes taken for trip 1: "))
t1_seconds=int(input("Enter the seconds taken for trip 1: "))

if t1_seconds >= 60:
    t1_minutes = t1_minutes + t1_seconds // 60
    t1_seconds = t1_seconds % 60
if t1_minutes >= 60:
    t1_hours = t1_hours + t1_minutes // 60
    t1_minutes = t1_minutes % 60
t1_total_duration = t1_hours * 3600 + t1_minutes * 60 + t1_seconds #seconds
print(f"The group will take {t1_hours} hours, {t1_minutes} minutes and {t1_seconds} seconds for trip_1.")

# For trip - 2
t2_hours=int(input("Enter the hours taken for trip 2: "))
t2_minutes=int(input("Enter the minutes taken for trip 2: "))
t2_seconds=int(input("Enter the seconds taken for trip 2: "))

if t2_seconds >= 60:
    t2_minutes = t2_minutes + t2_seconds // 60
    t2_seconds = t2_seconds % 60
if t2_minutes >= 60:
    t2_hours = t2_hours + t2_minutes // 60
    t2_minutes = t2_minutes % 60
t2_total_duration = t2_hours * 3600 + t2_minutes * 60 + t2_seconds
print(f"The group will take {t2_hours} hours, {t2_minutes} minutes and {t2_seconds} seconds for trip_2.")

# For both trips
total_duration_of_both_trips = t1_total_duration + t2_total_duration # seconds
total_duration_of_both_trips_minutes = total_duration_of_both_trips // 60 # minutes
total_duration_of_both_trips_hours = total_duration_of_both_trips // 3600 # hours
total_duration_of_both_trips_seconds = total_duration_of_both_trips % 60 # remaining seconds
total_duration_of_both_trips_minutes = total_duration_of_both_trips_minutes % 60 # minutes
print(f"The group will take {total_duration_of_both_trips_hours} hours, {total_duration_of_both_trips_minutes} minutes and {total_duration_of_both_trips_seconds} seconds for both trips.")