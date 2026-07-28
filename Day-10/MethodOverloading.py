class Calculator:

    def add(self,a,b,c=0):  # Assigning a default value
        print("Addition of 3 numbers", a + b + c)

obj = Calculator()
obj.add(1,2)  # 1 + 2 + 0
obj.add(3,4,5) # 3 + 4 + 5

