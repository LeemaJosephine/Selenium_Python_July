student ={
    'name':'Leema',
    'age':22,
    'gender':'male',
}

# Access Value
print(student["name"])
print(student["age"])
print(student["gender"])

print(student.get("city")) # Return None instead of an error if the key doesn't exist.

# Add new item
student["course"]="Python"
print(student)

# Update the item
student["age"]=26
print(student)

# Remove items
student.pop("gender")
print(student)

# Get only the keys
print(student.keys())

# Get only the values
print(student.values())