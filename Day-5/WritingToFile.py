# w - Create or overwrites
file = open("Sample.txt", "w")
file.write("This is an example file.")
file.close()

# r - read
file = open("Sample.txt", "r")
content = file.read()
print(content)
file.close()

# a -  append -> adding to the exsiting line
file = open("Sample.txt", "a")
file.write("Adding a new line")
file.close()

file = open("Sample.txt", "r")
content = file.read()
print(content)

