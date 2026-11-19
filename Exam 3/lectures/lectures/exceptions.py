'''

'''

class Student:
    #ToDo 1: Complete the constructor
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        #TAKE NOTES OF THIS. BELOW IS NEEDED IN SIDER TO PRINT THE ACTUAL INPUTS NOT THE OBJECT LOCATION IN MEMORY
    def __str__(self):
        return f"Student : {self.name}, GPA:  {self.gpa}"

    
    #TODO 2: Create 2 instances of Student class. 
s1 = Student("David", 2.8) #s1.__str__()
s2 = Student("Jamie", 3.95)
print(s1)
print(s2)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y 
    
    def __str__(self):
        return f"<{self.x}, {self.y}>"
    
    #OPERATOR OVERLOADING
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y) #ask: what is my self and what is my other?
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

v1 = Vector(2,1)
v2 = Vector(3,4)
v3 = v1 + v2 #v1.__add(v2)
v4 = v2 - v3
print(v1)
print(v3)

print(v4)
print(v1 == v2)

class Time:
    def __init__(self, hours, minutes):
        self.hours = hours 
        self.minutes = minutes
    
    def __str__(self):
        return f"{self.hours}:{self.minutes}"

hours = int(input("Enter hours: "))
minutes = int(input("Enter Minutes: "))

t1 = Time(hours, minutes)

print(t1)


'''next update'''

class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes
    def __str__(self):
        return f"{self.hours}:{self.minutes}"

    def __lt__(self,other): #less than 
        if self.hours < other.hours:
            return True
        elif self.hours == other.hours:
            if self.hours < other.minutes:
                return True
        return False


times = []
for i in range(3):
    user_input = input("Enter time (Hrs:Mins):") # 11: 46
    tokens = user_input.split(":") #tokens = ["11", "46"]
    times.append(Time(int(tokens[0]), int(tokens[1])))
print("List of time objects: ")
for time in times:
    print(time)

min_time = times[0]
for t in times:
    if t < min_time:
        min_time = t
print(f"\nEarliest time is {min_time}")

#times = list of times 

'''
min number in the list without using min
'''
numbers = [100, 50 ,29]
min_number = numbers[0]
for num in numbers:
    for i in range(len(numbers)):
        if numbers[i] < min_number:
            min_number = numbers[i]

print("Minimum number in the list is", min_number)