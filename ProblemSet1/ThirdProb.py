
# def calculateSquare(num):
#     return num ** 2 

# number = int(input("Enter the number : "))
# print("Square of the no. is : ", calculateSquare(number))

# print("h" * 5)
import math

def calculation(radius):
   area = math.pi * radius**2
   circumference = math.pi * 2 * radius
   return area , circumference

area , circumference = calculation(1)
print("Area : ", round(area,2))
print("Circumference : ", round(circumference,2))