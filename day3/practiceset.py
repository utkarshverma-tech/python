# Write a python program to display a user entered name followed by Good 
# Afternoon using input () function.
name = input("Enter your name: ")
print("Good Afternoon " + name)
# new method f string
print(f"Good Afternoon {name}")
# Write a program to fill in a letter template given below with name and date. 
# letter = '''  
# Dear <|Name|>, 
# You are selected! 
# <|Date|> 
# ''' 
letter = '''
Dear <|Name|>,
You are selected!
<|Date|>    
'''
print(letter.replace("<|Name|>","utkarsh").replace("<|Date|>","4 october 2025")) # ye utkarsh ko shivansh se replace kar dega

# Write a program to detect double space in a string.
name = ("utaksrh is a good  boy")
print(name.find("  ")) # ye double space ki starting index dega

# 4. Replace the double space from problem 3 with single spaces.
name = ("my name is utakarsh and i  am bad boy")
print(name.replace("  "," ")) # ye double space ko single space se replace kar dega





# 5. Write a program to format the following letter using escape sequence 
# characters
name = "my name is utkarsh\n and i am power full man \n\tThis country i am good \ "
print(name)