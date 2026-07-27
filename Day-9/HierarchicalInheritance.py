class Calculator:

    def add(self,a,b):
        c = a + b
        print("Addition", c)

class ScientificCalculator(Calculator):

    def square(self,a,b):
        c = a * a
        print("Square", c)

class GSTCalculator(Calculator):

    def gst(self,amount):
        c = amount * 0.18
        print("GST", c)

class CurrencyCalculator(Calculator):

    def convert(self):
        print("Currency Converter")

s = ScientificCalculator()
g = GSTCalculator()
c = CurrencyCalculator()

s.add(10,20)
s.square(10,20)

g.add(10,20)
g.gst(10)

c.add(10,20)
c.convert()

