"""
1A. Write a program that asks the user for thier name
and the age they will turn this year.
Then, calculate and print the year they were born,
adressing them by name.
"""
name = input("Enter your name : ")
age = int(input("Enter your age : "))
current_year = int(input("current_year = "))
birth_year = current_year -age
print("Hello", name+"!")
print ("Your Birth Year is",birth_year)
