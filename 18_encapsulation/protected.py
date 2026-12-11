# Private Access 

class A:
    def __init__(self,a):
        self.__a = a # variable i.e data (Special Names or prefixes with __) so it's PRIVATE 

class B(A):
    def showA(self):
        a = A(10)
        print(a.__a)

obj = B(100)
# obj.showA()


# Protected Access 

class A:
    def __init__(self,a):
        self._a = a # variable i.e data (Special Names or prefixes with _) so it's PROTECTED

class B(A):
    def showA(self):
        a = A(10)
        print(a._a)

obj = B(100)
obj.showA()

# print(obj.a)