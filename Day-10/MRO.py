class BasicCalculator:

    def add(self,a,b):
        c = a +b
        print("Addition", c)

    def sub(self,a,b):
        c = a - b
        print("Subtraction", c)

    def version(self):
        print("Basic Calculator")

class ScientificCalculator:

    def square(self,a,b):
        c = a * a
        print("Square", c)

    def cube(self,a,b):
        c = a * a * a
        print("Cube", c)

    def version(self):
        print("Scientific Calculator")

class AdvancedCalculator(ScientificCalculator, BasicCalculator):

    def mod(self,a,b):
        c = a % b
        print("Mod", c)

    def divide(self,a,b):
        c = a / b
        print("Division", c)

obj = AdvancedCalculator()
obj.add(1,2)
obj.sub(3,4)
obj.square(3,4)
obj.cube(3,4)
obj.mod(3,4)
obj.divide(3,4)

obj.version() # It finds version() in BasicCalculator first, so it stops searching.

print(AdvancedCalculator.mro())