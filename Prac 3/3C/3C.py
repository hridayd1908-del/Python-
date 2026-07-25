#Write a program to check a number is a palindrome or not.
num = input("Enter a number :")

if num == num[::-1]:
    print("Palindrome number")
else:
    print("Not a palindrome number:")
