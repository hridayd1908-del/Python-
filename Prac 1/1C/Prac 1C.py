"""
1C. Write a program to calculate Grade from total marks
     marks(%)  |   Grade
     90-100    |   A+
     80-89     |   A
     70-79     |   B
     60-69     |   C
     50-59     |   D
     below 50  |   F
"""
marks = float(input("Enter your marks ="))
if (marks >= 90):
   print("Grade A+")
              
elif(marks >= 80):
    print ("Grade A")

elif(marks >= 70):
    print ("Grade B")

elif(marks >= 60):
    print ("Grade C")

elif(marks >= 50):
    print ("Grade D")

else:
     print ("Grade F")
