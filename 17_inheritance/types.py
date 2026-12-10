# Types Of Inheritance

# Single Level Inheritance

class Father:
    def house(self):
        print("Has House")
    
class Son(Father): # Single Level Inheritance
    def car(self):
        print("Has Car")
        
son_object = Son()
son_object.car()
son_object.house()

print("=" * 50)

# Multi Level Inheritance

class GrandFather:
    def land(self):
        print("Has Land")

class Father(GrandFather): # Single Level Inheritance
    def house(self):
        print("Has House")
    
class Son(Father): # Multi Level Inheritance
    def car(self):
        print("Has Car")
        
son_object = Son()
son_object.car()
son_object.house()
son_object.land()

print("=" * 50)

# Multiple Inheritance

class GrandFather:
    def land(self):
        print("Has Land")

class Father(GrandFather): # Single Level Inheritance
    def house(self):
        print("Has House")
        
class Mother:
    def gold(self):
        print("Has Gold")
        
class Son(Father,Mother): # Multiple Inheritance
    def car(self):
        print("Has Car")
        
son_object = Son()
son_object.car()
son_object.house()
son_object.land()
son_object.gold()

print("=" * 50)

# Hierarchical Inheritance
class Father:
    def house(self):
        print("Has House")
    
class Son(Father): 
    def car(self):
        print("Has Car")
        
class Daughter(Father): 
    def business(self):
        print("Has Business")
        
son_object = Son()
son_object.car()
son_object.house()

daughter_object = Daughter()
daughter_object.house()
daughter_object.business()

print("=" * 50)

# Hybrid Inheritance
class A:
    def a(self):
        print("Has A")

class B(A):
    def b(self):
        print("Has B")
        
class C(A):
    def c(self):
        print("Has C")
        
class D(B,C):
    def d(self):
        print("Has D")
        
object_D = D()
object_D.a()
object_D.b()
object_D.c()
object_D.d()



