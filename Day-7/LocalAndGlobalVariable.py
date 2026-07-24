def demo():
    x = 50  # Local Variable
    print(x)

demo()

#print(x) # When trying to access outside the method, throws error.

company ="OpenAI"  # Global variable

def display():
    print("Access inside the method" , company)  # Can be used inside the method

display()
print("Accessing outside the method", company)  # Can be used outside the method

# Using Global Keyword

count = 0  # Global varibale

def increment():
    global count # Using inside method
    count += 1
    print(count)

increment()
increment()