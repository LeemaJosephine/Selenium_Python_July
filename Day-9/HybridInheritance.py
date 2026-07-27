class Calculator:

    def add(self,a,b):
        c = a + b
        print(c)

class ScientificCalculator(Calculator):

    def square(self,a,b):
        c = a * a
        print(c)

class FinalCalculator(Calculator):

    def emi(self):
        print("EMI Calculator")

class SmartCalculator(ScientificCalculator,FinalCalculator):

    def voice(self):
        print("Voice Calculator")

obj = SmartCalculator()
obj.add(1,2)
obj.square(3,4)
obj.emi()
obj.voice()