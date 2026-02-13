class Arithematic:
    def __init__(self,A,B):   # parameterised and magic method hai iisliye self keyword
        self.No1 = A
        self.No2 = B
        print("Object gets created successfully")

    def Addition(self):
        Ans = 0
        Ans self.No1 + self.No2
        return Ans

    def Subtraction(self):
        Ans = 0
        Ans self.No1 - self.No2
        return Ans

# ek hi class ke 2 obj bnaye
obj1 = Arithematic(11,10)       #Arithematic(id(obj1),11,10)  -> __init__(id(obj1),11,10)
obj2 = Arithematic(21,20)       #Arithematic(id(obj1),21,20)  -> __init__(id(obj1),21,20)

Ret = obj1.Addition()           #Addition(id(obj1)) -> Addition(1000)
print(Ret)

Ret = obj2.Substraction()       #Substraction(id(obj2))  -> Substraction(2000)
print(Ret)
