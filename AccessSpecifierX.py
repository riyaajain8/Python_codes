class Demo:
    def __init__(self):
        self.No1 = 10           #treated as public(_ nasto) no underscore
        self._No2 = 20          #treated as protected(1 _) using 1 underscore
        self.__No3 = 30         #treated as private(2 __) using 2 underscore

#obj
obj = Demo()
