user = int(input("enter your age: "))
if (user >= 18): # if user is greater than or equal to 18
    print("you are eligible to vote")
elif (user < 0): # if user is less than 0
        print("enter valid age")
elif (user == 0): # if user is equal to 0
        print("enter valid age")
     
else: # if user is less than 18
    print("you are not eligible to vote")
    