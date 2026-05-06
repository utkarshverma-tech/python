u = int(input("Enter a number : "))

for i  in range(2,u):
    if(u%i) == 0:
       print("number is not prime")
       break
else:
    print(" number is prime")
