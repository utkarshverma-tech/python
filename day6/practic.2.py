# Write a program to find out whether a student has passed or failed if it requires a 
# total of 40% and at least 33% in each subject to pass. Assume 3 subjects and 
# take marks as an input from the user.
marks1 = int(input("enter marks of first subject: "))
marks2 = int(input("enter marks of second subject: "))
marks3 = int(input("enter marks of third subject: "))
tottal_pracentage = (100*(marks1+marks2+marks3))/300
if tottal_pracentage>=40 and marks1>=33 and marks2>=33 and marks3>=33:
   print("you have passed the exam",tottal_pracentage)
else:
   print("you have failed the exam",tottal_pracentage)