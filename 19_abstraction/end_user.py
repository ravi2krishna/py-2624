# End User Buying Laptop

from dell_implementation import Dell

print("=" * 50)
print("         Customer Buying Dell Laptop")
print("=" * 50)
dell = Dell() # TypeError: Can't instantiate abstract class Dell without an implementation for abstract methods 'hdd', 'nw'
dell.processor()
print("=" * 50)
dell.ram()
print("=" * 50)
dell.hdd()
print("=" * 50)
dell.nw()
print("=" * 50)

# atm_object = ATM()
# atm_object.check_balance()
# atm_object.withdraw()
# atm_object.deposit()
# atm_object.change_pin()