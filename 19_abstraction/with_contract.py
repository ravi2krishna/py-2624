# With Abstraction - Abstract Classes 

# Contract Like Behavior 

# Laptop Contract - Government Said These Are Must Have Features For Building Laptops

# Abstract Classes 
from abc import ABC, abstractmethod 
class Laptop(ABC):
    
    # Abstract Methods (No Implementations)
    @abstractmethod
    def processor(self):
        pass 
    
    @abstractmethod
    def ram(self):
        pass 
    
    @abstractmethod
    def hdd(self):
        pass 
    
    @abstractmethod
    def nw(self):
        pass 
        