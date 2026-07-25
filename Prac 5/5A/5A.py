#Write a program to calculate factorial of a number using function.
def factorial (n):
    fact = 1
    for i in range(1,n+1):
        fact=fact*i
    return fact
f=factorial(5)
print (f'factorial : {f}')