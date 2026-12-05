# userAge = int(input("Enter your age : "))
# if(userAge > 100) : 
#     print("Buddhe ho gaye ho ")
# elif(userAge >= 18) :
#     print("You are eligible to vote")
# else :
#     print("You are not eligible to vote")

# ---------> 2 <----------

# userAge = int(input("Enter your age : "))
# today = input("Enter Day : ") 
 
# if(today == 'Wednesday') :


#     if(userAge < 18):
#         print("You have to pay $6")
#     else:
#         print("You have to pay $10")

# else :
#     if(userAge < 18):
#         print("You have to pay $8")
#     else:
#         print("You have to pay $12")
    
# print("Program Finished")

   
numbers = [2,5,10,-1,-3 , -8 ]
positiveCount = 0
for num in numbers :
    if(num > 0):
        positiveCount += 1
print("The count of positive no. is : ",positiveCount)