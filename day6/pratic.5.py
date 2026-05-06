sub1 = int(input("Enter your English marks: "))
sub2 = int(input("Enter your Math marks: "))
sub3 = int(input("Enter your Science marks: "))
sub4 = int(input("Enter your Hindi marks: "))
sub5 = int(input("Enter your Art marks: "))

total_marks = (sub1 + sub2 + sub3 + sub4 + sub5) / 5  # average percentage

if total_marks >= 90 and total_marks <= 100:
    grade = "Ex"
elif total_marks >= 80 and total_marks < 90:
    grade = "A"
elif total_marks >= 70 and total_marks < 80:
    grade = "B"
elif total_marks >= 60 and total_marks < 70:
    grade = "C"
elif total_marks >= 50 and total_marks < 60:
    grade = "D"
else:
    grade = "F"

print("Your percentage is:", total_marks)
print("Your grade is:", grade)
