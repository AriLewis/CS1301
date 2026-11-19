'''
Custom class exceptions. Will be in lab assignment
Exceptions are **kwargs
'''
print("Hi class")
class TooMuchWithdrawError(Exception): #custom must pass Exception
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise TooMuchWithdrawError("Withdraw amount exceeds balance.")
    return balance - amount

try:
    withdraw(100, 150)
except TooMuchWithdrawError as e:
    print("Custom error caught:", e)

'''
Modules:  Any python code with py extentions. vast

build in special __name__ to determin if the file was executed. is the "__main__"
if ___name__ == "__main__" excecutes only file runs as a script
'''
import math
import random

result = math.floor(18.4)
print(result) #18

random_number = random.random() # from zero to one
print(random_number)

'''
dependency vs client
dictionary of the loaded modules is store din sys.modules 

1. check if already imported
2. if not a new objec and inserted in sys.modules
3. the code in the module is executed in the new module's namespace
'''

'''
sys.module, sys.path
built-in module - comes preinstalled with Python i.e. sys,time, math
if not found interpreter looks for necessary in sys.path, a built in Python variable located in the sys module that has a list of directories containing modules.

sys.path variable initiallty contains the following:
1. the dicitonary of the executing script
2. a list of dictionaries specificed by the enviornment vriable PYTHONPATH
3. The directory where python where python is installed
'''

'''
WILL BE ON EXAM!!!!!!!!! WHAT IS PYTHONPATH - AN ENVIRAMENT VARIABLE. WHAT IS AN ENVIRONMENT VARIABLE? 
envirnment variable is mucg like a variable in a Python scriopt except that an enciornment vatriale is stored by the comuters operatingsystem and be accessed by every program running on the computer.  
PYTHONPATH ="c:\dirl;c\other\directory"
'''

'''
__name__ is a global script variable.
reload() - can be used to reload and re-execute the changed module. The reload() function is located in the importlib standard library module.


THIS WILL BE IN THE EXAM
__file__ specal name contains the pth to a module in the computer file syste,. ie. the value send_gemail.__file__ might be C:\\Users\\Aryona\\send_gmail.py
'''

'''
package is a directory that when imported gives access to all of the modules stored in the directory. 'To import a package a programmed write an import statement and gives the name of the directopry wher ethe packahe is locared to indicate that a directy is a package, the directory must include a file xalled __init__.py. Is often empty, but may include import statments that import subpaackages or module.

'''

'''
Refer to lecture 23 creating modules for all the definitions and about them. 
dir(), platform()
The last chapter from modules,files, and recurrsion rely a lot on the kahoot questions!! 
'''

'''
Blackjack example shown in class
'''




