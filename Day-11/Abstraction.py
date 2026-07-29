from abc import ABC, abstractmethod

class Calculator(ABC):

    @abstractmethod
    def add(self,a,b):
        pass

    @abstractmethod
    def sub(self,a,b):
        pass

    @abstractmethod
    def mul(self,a,b):
        pass

class BasicCalculator(Calculator, ABC):

    def add(self,a,b):
        c = a + b
        print("Addtion of 2 numbers: ",c)

    def sub(self,a,b):
        c = a - b
        print("Subtraction of 2 numbers: ",c)

class BaseCalculator(BasicCalculator):

    def mul(self,a,b):
        c = a * b
        print("Multiplication of 2 numbers: ",c)


obj = BaseCalculator()
obj.add(1,2)
obj.sub(3,4)
obj.mul(5,6)



