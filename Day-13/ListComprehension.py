emails = [f"user{i}@gmail.com" for i in range(1, 4)]
print(emails)

even = [i for i in range(20) if i%2==0]
print(even)

#Generators
names =["John", "Smith", "Test", "User", "Abc"]
def users():
    for i, name in enumerate(names, start=1):
        yield f"{name}{i}"

for user in users():
    print(user)

# Iterator
iterator = iter(names)
print(next(iterator))
print(next(iterator))

#Decorator

def logger(func):  ## func -> original function (login)
    def wrapper(): ## Adds extra functionality
        print("Execution Started")
        func()
        print("Execution Ended")
    return wrapper # Return the modifies function

@logger
def login():
    print("Login Test")

login()

# Context Manager
with open("names.txt", "w") as f:
    f.write("Hello World")

