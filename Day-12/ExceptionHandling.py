num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
language = ["Python","C++"]

try:
    result = num1 / num2 # ZeroDivision
    print(language[6]) # IndexError
    print(result)
except ZeroDivisionError:
    result = num1 / 1
    print("Expect block", result)
    print("0 entered by mistake, so dividing by 1")
except IndexError as e:
    print("Index out of range")
    print(language)
    print(e) # Prints the exception description
except:
    print("Unexpected error:")

finally:
    print("Closing program")

