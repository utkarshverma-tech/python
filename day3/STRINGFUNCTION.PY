# upper function
a = "utaksrh" # ye single string hai
print(a.upper())

# lower function
a = "UTKARSH" # ye single string hai
print(a.lower())

# title function
a = "utkarsh is a good"
print(a.title())

# capitalize function
a = "utkarsh is a good" # ye single string hai
print(a.capitalize())

# strip function
a = "   utkarsh   " # ye single string hai  
print(a.strip()) # ye dono side ke space ko remove kar dega

#replace function
a = "i am utkarsh verma "
print(a.replace("utkarsh","shivansh")) # ye utkarsh ko shivansh se replace kar dega

# split function
a = "i am utkarsh verma "
print(a.split(" ")) # ye space ke basis pe string ko tod dega aur list bana dega
#join function
a = ["i","am","utkarsh","verma"]
print(" ".join(a)) # ye list ko space ke basis pe jod dega aur string bana dega
# find function
a = "i am utkarsh verma "   
print(a.find("utkarsh")) # ye utkarsh ki starting index dega
#count function
a = "i am utkarsh verma utkarsh"    
print(a.count("utkarsh")) # ye utkarsh kitni baar aaya he ye dega

# startswith() & endswith()
a = "Python"
print(a.startswith("Py"))
print(a.endswith("on"))
#len function
a = "utkarsh"   
print(len(a)) # ye string ki length dega

