def add(a,b):
    c = a + b
    return c

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
result = add(a,b)

if result > 20:
    print("The result is greater than 20")
else:
    print("The result is less than 20")

print("Returning multiple values")

def calculation(a,b):
    addition = a + b
    sub = a - b
    mul = a * b
    div = a / b

    return addition, sub, mul, div

a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
addition, sub, mul, div = calculation(a,b)
print(addition, sub, mul, div)

print("Returning Boolean")

def is_even(num):
    return num % 2 == 0  # Returns true is the condition passes, return false if the condition fails

print(is_even(10))
print(is_even(5))