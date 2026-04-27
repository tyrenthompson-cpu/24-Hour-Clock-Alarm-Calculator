# Part 2: 24-Hour Clock Alarm Calculator

current_time = int(input("Enter the current time (0-23): "))
wait_hours = int(input("Enter the number of hours to wait for the alarm: "))

alarm_time = (current_time + wait_hours) % 24

print(f"The alarm will go off at {alarm_time}:00 on a 24-hour clock.")
