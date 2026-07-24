class Student:

    school_name ="ABC School"  # Class Variable, shared by all the objects

    def __init__(self):
        self.name = "John" # Instance Variable they belong to object

    # Normal/Instance Method
    def details(self):
        age = 20  # Local variable
        print(age)

    # Class Method  - No object creation is required
    @classmethod
    def show_school_name(cls):
        print(cls.school_name)

    #Static Method
    @staticmethod
    def add(a,b):
        print(a+b)

# Creating object to call Normal methods and Constrcutor
obj = Student()
print(obj.name)
print(obj.school_name)
obj.details()

obj1 = Student()
print(obj1.name)
print(obj1.school_name)
obj1.details()

# Calling the classmethod using class name
Student.show_school_name() # Python passes class as first argument
print(Student.school_name)

# Calling class method using obj
obj3 = Student()
obj3.show_school_name()
print(obj3.school_name)

# Calling Static Method
Student.add(10,20)
