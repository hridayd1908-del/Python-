""" Write a program to find fibonacci series using while loop."""
num = int(input("Enter the length of series : "))
i = 1 
a = 0 
b = 1
print (a,b, end =" ")

while i<=num-2:
    c = a+b
    print (c,end=" ")
    a = b
    b = c
    i +=1

"""Using for Loop"""
num = int(input("Enter the length of series : "))
a = 0 
b = 1

print (a,b, end =" ")

for i in range (1, num-1):
    c = a+b
    print (c,end=" ")
    a = b
    b = c
    i +=1
