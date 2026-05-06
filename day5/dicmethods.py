students = {
    "utkarsh" : 80,
    "rohan": 30,
    "shivansh": 89
}
print(students.items()) #yhaa items se ham dic ke ender ki saare items print kara saktye he
print(students.values()) # ye value nikalne ke liye
print(students.keys()) # ye value ki key nikalne ke liye
students.update({"utkarsh" : 90, "verma" : 80})
print(students)

print(students.get("utkarsh")) #esme naam change karne per none ata he 
print(students["utkarsh"])  # error ayega agar key ka naam change kiya