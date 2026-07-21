def greet(name): # parameter
    print("Hello", name)

greet("John")  # argument

# Multiple and positional argument
def add(a,b):
    c = a + b
    print("The addition of a and b is", c)

add(10,20)

# Named argument
def employee(name,age):
    print(name,age)

employee(age=20, name="John")

# Default Values

def display(name="Guest"):
    print("Hello", name)

display()
display("Leema")

def sigin(username="admin",password="admin123"):
    print(username,password)

sigin()
sigin("testuser", "testuser123")
