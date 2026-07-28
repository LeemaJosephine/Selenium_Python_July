class Calculator:

    def add(self, *numbers):  # Stores the value inside tuple
        print(sum(numbers))

obj = Calculator()
obj.add(1,2)
obj.add(3,4,5)
obj.add(1,2,4,5)
obj.add(3,4,5,6,7,8,9)

class SmartCalculator:

    def add(self, *numbers):

        total = 0
        for n in numbers:
            total = total + n

        print("Addition", total)

obj = SmartCalculator()
obj.add(1,2)
obj.add(3,4,5,6,7,8,9)

class Student:

    def details(self,*args):
        name = args[0]
        age = args[1]
        course = args[2]

        print("Name:", name)
        print("Age:", age)
        print("Course:", course)

obj = Student()
obj.details("Test user", 10, "Python")
