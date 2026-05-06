# 2. Write a program to greet all the person names stored in a list ‘l’ and which starts 
# with S. 
l = ["utkarsh", "Verma", "Vikram", " sachin"]
for name in l:
    if(name.startswith("V")):
        print(f"hello{name}")