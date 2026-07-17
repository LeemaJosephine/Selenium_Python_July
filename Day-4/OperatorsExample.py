a = 20
b = 6

print("Arithemetic Operators")
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**2)

print("Comparison Operators")

a = 15
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

print("Logical Operators")

age = 22
salary = 40000

# Person age should be above 18 and their salary should be above 30000
print(age > 18 and salary > 30000)

# Person age should be above 18 and their salary should be about 50000
print(age > 18 and salary > 50000)

# Person age should be above 18 or their salary should be about 50000
print(age > 18 or salary > 50000)

# Age should not be greater than 18
print(not(age > 18))

print("Assignment Operators")

x = 10

x += 5  # x = x + 5
print(x)

x -= 2 # x = x - 2
print(x)

x *= 2  # x = x * 2
print(x)

x /= 2  # x = x /2
print(x)

x %= 2 # x = x % 2
print(x)

x **= 2  # x = x ** 2
print(x)

x //= 2  # x = x // 2
print(x)

print("Membership Operators")

fruits = ["Apple", "Orange", "Banana"]

print("Apple" in fruits)
print("Orange" not in fruits)
print("Mango" not in fruits)
