'''
Write a program that accepts a list of daily tempearatures (in 'C) for a week from the user.
1. Print the full list of temperatures
2. Print the temperature of the first and last day.
3. Print the tempeature from day 3 to day 5.
4. Calculate and print the average  temperature of the week.
'''
#Accept temperautres for 7 days 
temps = []

for i in range(7):
    temp = float(input(f"Enter temperature for Day {i+1}: "))
    temps.append(temp)
#1. Print the full list of temperatures
print("\nFull list of temperatures:")
print(temps)

#2. Print the temperature of the first and last day.
print("\nTemperature of the first day:", temps[0])
print("Temperature of the last day:", temps[-1])

#3. Print the tempeature from day 3 to day 5.
print("\nTemperatures from Day 3 to Day 5: ")
print(temps[2:5])

#4. Calculate and print the average  temperature of the week.

average = sum(temps) / len(temps)
print("\nAverage temperature for the week:", round(average, 2), "*C")