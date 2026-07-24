class Student:

    def __init__(self,name,age):
        print(name,age)

    def display(self,name,age):
        print(name,age)

student1 = Student("John",20)
student1.display("Leema",20)  # calling method using object
