# Private Access 

class A:
    def __init__(self,a):
        self.__a = a # variable i.e data (Special Names or prefixes with __) so it's PRIVATE 

obj = A(10)

print(obj.a) 

# Real World Use Case 
class CreditCardPayment:
    def __init__(self,card_number,card_pin,bank_name):
        self.__card_number= card_number # Encapsulated
        self.__card_pin= card_pin # Encapsulated 
        self.bank_name= bank_name # No Encapsulation 
