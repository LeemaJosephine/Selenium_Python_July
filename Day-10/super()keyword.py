class Person:
    def __init__(self,name):
        self.name = name

    def print_name(self):
        print(self.name)

class Student(Person):
    def __init__(self,name,course):
        super().__init__(name) # this calls the parent class constructor
        self.course = course

    def display(self):
        super().print_name()  # this calls the parent class method
        print(self.course)


obj = Student("Test user", "Python")
obj.display()

