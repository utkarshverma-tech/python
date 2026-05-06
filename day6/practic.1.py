# Write a program to find the greatest of four numbers entered by the user
u = int(input("enter a first number: "))
v = int(input("enter a second number: "))
w = int(input("enter a third number: "))
x = int(input("enter a fourth number: "))
if u>v and u>w and u>x:
    print("the greatest number is:",u)
elif v>u and v>w and v>x:
    print("the greatest number is:",v)
elif w>u and w>v and w>x:
    print("the greatest number is:",w)
elif x>u and x>w and x>v:
    print("the greatest number is:",x)    