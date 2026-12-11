# Without Abstraction - Concrete (Normal) Classes 

# Contract Like Behavior 

# Laptop Contract - Government Said These Are Must Have Features For Building Laptops

# Concrete (Normal) Classes 
class Laptop:
    
    # Concrete Methods
    def processor(self):
        print("Laptop")
        print("Designed")
        print("With")
        print("Latest")
        print("Processor")
        
    def ram(self):
        print("Laptop")
        print("Designed")
        print("With")
        print("Latest")
        print("RAM")
        
    def hdd(self):
        print("Laptop")
        print("Designed")
        print("With")
        print("Latest")
        print("Hard Disk")
        
    def nw(self):
        print("Laptop")
        print("Designed")
        print("With")
        print("Latest")
        print("WIFI")
        

# Implementations -> Companies Who Wants To Manufacture Laptops 
class Dell(Laptop):
    def processor(self):
        print("Dell")
        print("Laptop")
        print("Designed")
        print("With")
        print("Latest")
        print("Processor")
        
    def ram(self):
        print("Dell")
        print("Laptop")
        print("Designed")
        print("With")
        print("Latest")
        print("RAM")
        
    # NOTE: Dell doesn't have Hard Disk and Wi-fi Network, 
    # but still able to sell the Laptops Without Any Contract Binding 

# End User 
print("=" * 50)
print("         Customer Buying Dell Laptop")
print("=" * 50)
dell = Dell()
dell.processor()
print("=" * 50)
dell.ram()