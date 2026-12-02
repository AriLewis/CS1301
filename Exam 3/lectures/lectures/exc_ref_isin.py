'''
Topics: 
1. isinstance()v  - returns a true or false boolean, depending on if the matching type
2. Python referencing
3. Python Exceptions
'''

from re import X


age = 25
print(isinstance(age,int)) #True!


message = "Hello World"
print(isinstance(message,str)) #True

class Student:
    def __init__(self, name, major):
        self.name = name
        self.major = major

s1 = Student("Alice", "CompSci") # Instance
print(isinstance(s1, str)) #False. If input, true.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y) #THIS WILL BE IN EXAM 3 isinstance()
    
    def __str__(self):
        return f"<{self.x}, {self.y}>"

v1 = Vector(1,2)
v2 = Vector(3,4)
v3 = v1 + v2 #Remember must defined what the operation type is
#v1 is self. v2 is other
print(v3)

x = 10
y = x
del x
print(y) #prints 10

a = [10, 20, 30]
b = a.copy() # or b = a[:] this does not affect a.
b.append(40)
print(a) #10, 20, 30

'''
Python Referencing :youtube video find it for later
- garbage collection
- not covering strings
- only need to know about int, float, list. More than likely will be about list on the exam such as above
'''

'''
Python Exceptions
1. NameError - built in exceptions 

'''

a = [10, 20, 30]
# print(a[10]) IndexError

#try:
 #   print(n)
#except:
 #   print("There is an Error", n) #prevents a crash

#try:
 #   print(n)
#except NameError:
 #   print("NameError means something is probably undefined") # This will catch only NameErrors

x = 2
try:
    #print(x/0) #ZeroDivisionError
    print(x/1)
except NameError:
    print("NameError means something is undefined")
except ZeroDivisionError:
    print("ZeroDivisionError. Remove division by zero")
else:
    print("No Errors!")
finally: #Exceutes no matter what.
    print("I'm going to print with or without an error")

#The value only prints when there is no error. 

x = 2
try:
    #print(x/0)
    if not type(x) is str:
        raise TypeError("Only strings are allowed") # when to use raise? 
except NameError:
    print("NameError means something is undefined")
except ZeroDivisionError:
    print("ZeroDivisionError. Remove division by zero")
except Exception as error: #exception takes ANY kind of error
    print(error)
else:
    print("No Errors!")
finally: #Exceutes no matter what.
    print("I'm going to print with or without an error")


print("Let's Divide Two Numbers")
try:
    x = int(input("Enter numerator"))
    y = int(input("enter denominator: "))
    result = x/y
    print(result)
except(ZeroDivisionError):
    print("Cant divide by zero")
except ValueError:
    print("Please enter valid number")

#"as" lets you get more info about the exception
try:
    x = int("abc")
except ValueError as e:
    print("Caught an error:", e)

def withdraw(balance, amount):
    if amount > balance: 
        raise ValueError("Insuffident Funds")
    return balance - amount

try: 
    withdraw(100, 200)
except ValueError as e:
    print("Transaction failed: ", e)


