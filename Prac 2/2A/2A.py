"""
2A. Write a program to print the factorial of a number using while loop.
"""
num = int(input("Enter a number = "))
i = 1 
fact = 1
while i<=num:
    fact = fact*i
    i+=1
print (f'factorial : {fact}')


""" Using for loop"""
num = int(input("Enter a number = "))
fact = 1
for i in range(1, num + 1):
    fact = fact*i
print (f'factorial : {fact}')


