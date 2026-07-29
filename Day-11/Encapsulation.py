class Calculator:

    def __init__(self):
        self.brand ="Casio"  # Public varibale
        self._model = "FX-981ES" # Protected Variable
        self.__result = 0  # Private vatiable

    def add(self,a,b):
        self.__result = a+b
        return self.__result

    def sub(self,a,b):
        self.__result = a-b
        return self.__result

    # Getter method
    def get_result(self):
        return self.__result

    # Setter methods
    def reset_value(self,a):
        self.__result = a

# Create Object
cal = Calculator()

# Public Variable
print(cal.brand)

# Protected Variable
print(cal._model)

# Private Variable - Accessing private variable through object is not possible
#print(cal.__result)

# Using methods
print(cal.add(10,20))
print(cal.sub(10,20))

cal.reset_value(1)

# Access private variables through getter methods
print(cal.get_result())

