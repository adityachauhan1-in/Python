userName = input("Enter your Name") 
userAge  = int(input("Enter your Age"))
userHeight = float(input("Enter your Height"))
isStudent = True 
userCollege = input("Enter Your college Name")

print(type(userName))
print(type(userAge))
print(type(userHeight))
print(type(isStudent))
print(type(userCollege))

print("User Age into Float") 
print(float(userAge))

print("User Height into Integer") 
print(int(userHeight))
 

print("Age + Height is " , userAge + int(userHeight))

# Adding an integer and string cause error because Python does not allow direct addition
#  between two different data types when their meanings are incompatible.