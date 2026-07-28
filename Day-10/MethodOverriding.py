class BasicCalculator:

    def add(self,a,b):
        c = a + b
        print("Addition of 2 number", c)

    def sub(self,a,b):
        c = a - b
        print("Subtraction of 2 number", c)

    def multiply(self,a,b):
        c = a * b
        print("Multiplication of 2 number", c)

class ScientificCalculator(BasicCalculator):

    def add(self,a,b):## Method overriding
        super().add(a,b)  # when we want both parent and child methods
        c = a + b + 1
        print("Addition of 3 number", c)

obj = ScientificCalculator()
obj.add(1,2,3)
obj.sub(4,5)
obj.multiply(5,6)