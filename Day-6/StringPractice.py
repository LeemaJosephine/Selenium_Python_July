word = "Python"

print(word[0])
print(word[1])
print(word[-1])

# String slicing

text = "Automation"

print(text[0:4])
print(text[4:])
print(text[:4])
print(text[-4:])

# String searching

course = "Python Automation"

if "Python" in course:
    print("Python found")
else: 
    print("Python not found")

print("Java" in course)

# find()

print(course.find("Automation")) # Prints the index where the string starts

print(course.find("Java")) # prints -1 if the string not found

# count()

print(course.count("o")) # return how many times the particular character is present.

# upper case, lower and replace
print(course.upper())
print(course.lower())
print(course.replace("Python", "Java"))