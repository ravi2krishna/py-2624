# Method Overloading

class MathOps:
    
    def add(self,a,b):
        return a + b 
    
    def add(self,a,b,c):
        return a + b + c 
    
obj = MathOps()

# print("Sum Of Number: ",obj.add(1,2)) # TypeError: MathOps.add() missing 1 required positional argument: 'c'
print("Sum Of Number: ", obj.add(1,2,3))

print("=" * 50)

class MathOps:
    
    def add(self,*numbs):
        return sum(numbs)
    
obj = MathOps()

print("Sum Of Number: ",obj.add(1,2)) 
print("Sum Of Number: ", obj.add(1,2,3))
print("Sum Of Number: ", obj.add(1,2,3,4,5))