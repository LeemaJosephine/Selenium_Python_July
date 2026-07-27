class BasicCalculator:

    def add(self,a,b):
        c = a +b
        print("Addition", c)

    def sub(self,a,b):
        c = a - b
        print("Subtraction", c)

class ScientificCalculator(BasicCalculator):

    def square(self,a,b):
        c = a * a
        print("Square", c)

    def cube(self,a,b):
        c = a * a * a
        print("Cube", c)

obj = ScientificCalculator()  # Using child class object calling the parent class method
obj.add(1,2) # Parent Class
obj.sub(1,2) # Parent Class
obj.square(1,2) # Child Class
obj.cube(1,2) # Child clas
