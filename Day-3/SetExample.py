numbers ={10, 20, 30, 20, 30}
print(numbers)

# Add element - add one element
numbers.add(40)
print(numbers)

# update element - adds multiple elements
numbers.update({50,60,100})
print(numbers)

# To remove
numbers.remove(50) # this will throw error if the element is not present
print(numbers)

numbers.discard(50) # this will not throw any error if the element is not present.
print(numbers)

