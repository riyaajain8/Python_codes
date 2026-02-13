#polymorphism (overriding) runtime polymorphism and method overriding

class Parent:
    def __init__(self):
        print("Inside parent constructor")
        
    def fun(self):
        print("Inside fun method of parent")

class Child(Parent):
    def __init__(self):
        super().__init__()         
        print("Inside child constructor")
      
    def fun(self):
        super().fun()   #isse parent ke fun me jayenge pehle
        print("Inside fun method of child")

cobj = Child()

cobj.fun()
# jiska obj tum create krte ho even in parent aur child me same method ho still jiska obj bnaya uski method call hogi
