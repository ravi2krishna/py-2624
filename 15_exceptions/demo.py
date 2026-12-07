# Exception Handling 

# When No Errors -> Nothing To Handle

print("Program Execution Started")

num1 = 10
num2 = 5

print("Result: ", num1 / num2)

print("Program Execution Completed")

print("=" * 50)

# When Error Present -> Program Stopped 

print("Program Execution Started")

num1 = 10
num2 = "5"

# print("Result: ", num1 / num2) # TypeError: unsupported operand type(s) for /: 'int' and 'str'

print("Program Execution Completed")

print("=" * 50)

# When Error Present -> We Want To Handle Exceptions

print("Program Execution Started")

num1 = 10
num2 = "5"

try:
    print("Result: ", num1 / num2) 
except:
    print("WARNING!!! Don't Divide Numbers With Strings")

print("Program Execution Completed")

print("=" * 50)


print("Program Execution Started")

num1 = 10
num2 = 5

try:
    print("Result: ", num1 / num2) 
except:
    print("WARNING!!! Don't Divide Numbers With Strings")

print("Program Execution Completed")

print("=" * 50)


print("Program Execution Started")

num1 = 10
num2 = 0

# print("Result: ", num1 / num2) # ZeroDivisionError: division by zero

print("Program Execution Completed")

print("=" * 50) 


print("Program Execution Started")

num1 = 10
num2 = 0

try:
    print("Result: ", num1 / num2) # ZeroDivisionError: division by zero
except:
    print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero")
print("Program Execution Completed")

print("=" * 50) 

print("Program Execution Started")

num1 = 10
num2 = 3

try:
    print("Result: ", num1 / num2) # ZeroDivisionError: division by zero
except:
    print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero")
print("Program Execution Completed")

print("=" * 50) 


print("=" * 50) 

# When Multiple Errors Come
print("Program Execution Started")

# numbers = [1,2,'three',0,4]
# numbers = [1,2,0,4]
numbers = [1,2,4]

for num in numbers:
    print(1/num) # 1/1 - 1/2 - 1/three - 1/0 - 1/4 
    # TypeError: unsupported operand type(s) for /: 'int' and 'str'
    # ZeroDivisionError: division by zero
print("Program Execution Completed")

print("=" * 50) 

# When Multiple Errors Come
print("Program Execution Started")

numbers = [1,2,'three',0,4]

for num in numbers:
    try:
        print(1/num) # 1/1 - 1/2 - 1/three - 1/0 - 1/4 
    # TypeError: unsupported operand type(s) for /: 'int' and 'str'
    # ZeroDivisionError: division by zero
    except:
        print("OOPS!!!!!! Something Went Wrong")
print("Program Execution Completed")

print("=" * 50) 

# When Multiple Errors Come
print("Program Execution Started")

numbers = [1,2,'three',0,4]

for num in numbers:
    try:
        print(1/num) # 1/1 - 1/2 - 1/three - 1/0 - 1/4 
    # TypeError: unsupported operand type(s) for /: 'int' and 'str'
    # ZeroDivisionError: division by zero
    except TypeError:
        print("OOPS!!!!!! Don't Divide Numbers With Strings")
    except ZeroDivisionError:
       print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero") 
print("Program Execution Completed")

print("=" * 50) 

# else used to keep the code that should run, if No Exception was raised in try block

print("Program Execution Started")

num1 = 10
num2 = 0

try:
    print("Result: ", num1 / num2) # ZeroDivisionError: division by zero
except:
    print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero")
else:
    print("Calculation Was Successful")

print("Program Execution Completed")

print("=" * 50) 

# else used to keep the code that should run, if No Exception was raised in try block

print("Program Execution Started")

num1 = 10
num2 = 5

try:
    print("Result: ", num1 / num2) # ZeroDivisionError: division by zero
except:
    print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero")
else:
    print("Calculation Was Successful")

print("Program Execution Completed")

print("=" * 50) 

# finally: Always Runs Code whether exception is there or not
print("Program Execution Started")

num1 = 10
num2 = 5

try:
    print("Result: ", num1 / num2) # ZeroDivisionError: division by zero
except:
    print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero")
else:
    print("Calculation Was Successful")
finally:
    print("Closing All Files and Database Connections")

print("Program Execution Completed")

print("=" * 50) 

# finally: Always Runs Code whether exception is there or not
print("Program Execution Started")

num1 = 10
num2 = 0

try:
    print("Result: ", num1 / num2) # ZeroDivisionError: division by zero
except:
    print("ERROR - Check Out - https://en.wikipedia.org/wiki/Division_by_zero")
else:
    print("Calculation Was Successful")
finally:
    print("Closing All Files and Database Connections")

print("Program Execution Completed")

print("=" * 50) 

# Without User Defined Exceptions
age = int(input("Enter Your Age: "))
if age < 18:
    print("You Cannot Vote")
else:
    print("You Can Vote")
    
print("=" * 50) 

# With User Defined Exceptions
class UnderAgeError(Exception):
    pass 

age = int(input("Enter Your Age: "))
if age < 18:
    # print("You Cannot Vote")
    # raise TypeError
    # raise UnderAgeError # # ZeroDivisionError: division by zero
    raise UnderAgeError("Below 18 Cannot Vote") # UnderAgeError: Below 18 Cannot Vote
else:
    print("You Can Vote")
    
print("=" * 50) 