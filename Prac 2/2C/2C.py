"""Write a program to calculate sum of individual digits of a number, entered by user."""
x = int(input("Enter a number : "))
sum = 0
while x>0:
    y = x%10
    sum=sum+y
    x=x//10
print('Sum of individual digits :', sum)

"""Using for loop"""

x = int(input("Enter a number : "))
count = len(str(x))
sum = 0
for i in range(count):
    y = x%10
    sum=sum+y
    x=x//10
print('Sum of individual digits :', sum)