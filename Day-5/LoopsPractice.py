for i in range(11):
    print(i)

print("End of Program")
# Iteration 1 -> value of i will be 0
# Iteration 2 -> value of i will be 1
# Iteration 3 -> value of i will be 2
#.
#.
# Iteration 10 -> value of i will be 11

for i in range(2,11):
    print(i)

print("End of Program")

for i in range(2,11,2):
    print(i)

print("Loop through a String")

name = "Python"
for letter in name:
    print(letter)

print("Loop through a list")
fruits = ["apple", "orange", "banana"]
for fruit in fruits:
    print(fruit)

print("____________________________________________")
print("While Loop")
print("____________________________________________")

count = 1

while count <= 10:
    print(count)
    count += 1

print("____________________________________________")
print("Break statement")
print("____________________________________________")

for i in range(10):
    if i == 5:
        break

    print(i)
print("____________________________________________")
print("Continue statement")
print("____________________________________________")

for i in range(10):
    if i == 5:
        continue

    print(i)

print("____________________________________________")
print("Pass statement")
print("____________________________________________")

for i in range(10):
    if i == 5:
        pass
    print(i)