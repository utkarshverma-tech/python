a = 89
b = "harry"
c = 9.7

x = type(a)
y = type(b)
z = type(c)

print(x) #<class 'int'>
print(y) #<class 'str'>
print(z) #<class 'float'>

a = ("89")
b = float(a)
print(type(b))