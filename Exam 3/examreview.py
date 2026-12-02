'''
Classes: Constructors, Creating objects, Instance methods, Instance attributes, Class attributes, Special methods (__str__), Operator overloading, Python Referencing, Lists referencing
Exceptions: try and except, raise, Custom exceptions
Modules: import, dir(), from keyword, if __name__ == "__main__", Packages, __init__.py file
Files: Reading files: open(), read(), readlines(), readline(), and close(), File opening modes, Writing files: write(), The with statement, Interacting with file systems using the os module (os.path), CSV files
Recursion: Decomposition, Composition, Base case
'''


# Classes

'''
Attributes, methods, and constructors
'''

#This function takes self as an argument, self is a local variable
class Robot:
    def __init__(self, givenName, givenColor, givenWeight):
        self.name = givenName
        self.color = givenColor
        self.weight = givenWeight
    def introduce(self):
        print("My name is", self.name) #Self refers to the current object of the class.

'''
When you use init, you can no longer use default class constructor. i.e, r1 = Robot() r1.name ="Tim" ... 
Must be: r1 = Robot("Tim", "Blue", 40) r1.introduce()

Custom vs Default Constructor
- no init, default yes.
- init must use costume constructor.

SELF SHOULD BE THE FIRST ARGUMENT PASSED *****

Instance Method - any function or method defined within a class is refered to as an instance method.
    - to class does not need self since self is within the local scope of that class.
'''
class Person:
    def __init__(self, name, personality, isSitting):
        self.name = name
        self.personality = personality
        self.isSitting = isSitting

student_data = {'name': 'Alex', 'id': 123}

#get a missing key (no default)
val1 = student_data.get('major')

#get a missing key (with a default)
val2 = student_data.get('gpa', 4.0)

#Get an existing key
val3 = student_data.get('name')

print(f"{val1}, {val2}, {val3}")


'''
SHORT ANWSER ON THE EXAM: Give class, write the different parts.
'''
class Student:
    school = "GSU"

def __init__(self, name, major):
    #TODO 1
    self.name = name
    self.major = major

    #TODO 3 - def introduce
    def introduce(self):
        print(f"Hi, I'm {self.name}, and I study {self.major} at {Student.school}")

    def __str__(self): #Prevents from printing the memory location when using print()
        return f"{self.name}, {self.major}"

#TODO 2 - Create 2 instances of student with arbituary attributes

s1 = Student("John", "Computer Science")
s2 = Student("Mike", "Mathematics")

#TODO 4: Call introduce for s1 and s2
s1.introduce()
s2.introduce()

'''
Note: New class = new type in Python
class_attributes.py has an example for Lab Exam 3
'''

'''
Class Attribute vs. Instance Attribute
Class Attribute = shared by all instances
'''
class Car:
    wheels = 4 #class attribute
    def __init__(self, brand, model):
        self.brand = brand #instance attribute
        self.model = model #instance attribute

car1 = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic")

car1.wheels = 6 #creates a new instance attribute, does not affect the class
Car.wheels = 8 #changing the class attribute for all instances (except car1)