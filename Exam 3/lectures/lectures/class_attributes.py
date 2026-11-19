'''
Class Attribute - shared by all instances
Instance attributes
'''
class Car:
    wheels = 4 # Class attribute
    def __init__(self, brand, model):
        self.brand = brand #instance attribute
        self.model = model #instance attribute

car1 = Car("Toyota", "Camry")
car2 = Car("Honda","Civic")

print(car1.wheels)
print(car1.brand)

#Modifying instance and class attributes
car1.wheels = 6 # creates a new instance attribute, does not affect the class
Car.wheels = 8 #changing the class attribute for all instances (except car1)

print(car1.wheels)
print(car2.wheels)


#SHORT AWNSER QUESTION ON EXAM. GIVES CLASS, WRITE THE DIFFERENT PARTS.
class Student:
    school = "GSU"

    def __init__(self, name, major):
        #ToDo 1
        self.name = name
        self.major = major

        # ToDo 3 - def introduce
    def introduce(self):
            print(f"Hi, I'm {self.name}, and I study {self.major} at {Student.school}") 
    
    def __str__(self):
        return f"{self.name}, {self.major}" # This makes it so it doesn't print hte memory location using print()

#To do 2: create 2 instances of student wit arbituary attributes
s1 = Student("John", "Computer Science")
s2 = Student("Mike", "Mathematics")

#ToDO 4: Call introduce for s1 and s2
s1.introduce()
s2.introduce()

print(s1) #gives where s1 is stored in the memory address
print(type(s1))

#New class = new type in python
'''
This Entire section is about creating a library
LAB EXAM THREEW WILL BE JUST LIKE THIS
'''
class Book:

    def __init__(self, title, author): #self refers to the current object of the class 
        #TO DO NUMBER 1
        self.title = title
        self.author = author
        self.is_borrowed = False #automatically false. instance attribute

        # TODO NUMBER 2
    def __str__(self): #without this it would print the memory location
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by '{self.author}' - {status}"
    
book1 = Book("Great Gatsby", "Scoot Fitz Gerald")
print(book1)

class Library:
    def __init__(self):
        self.books = [] #instance attribute
    
    def add_book(self,book):
        self.books.append(book) #Add onto the list 
    
    def borrow_book(self, title):
        for book in self.books:
            if book.title == title and not book.is_borrowed:
                book.is_borrowed = True
                print(f"You have borrowed '{book.title}")
                return
            print(f"Sorry, '{title}' is not available")

    def return_book(self, title):
        for book in self.books:
            if book.title == title and book.is_borrowed:
                book.is_borrowed = False
                print(f"You have returned '{book.title}'")
                return
            print(f"'{title}' was not borrowed from this library")
    def display_books(self):
        print("\nLibrary Collection: ")
        for book in self.books:
            print(book)
        
#Create some bookobjects
book1 = Book("The Great gatspby", "Scotts fitz Gerald")
book2 = Book("Animal Farm", "George Orwall")
book3 = Book("100 years of Solidtute", "Gabriel Garcia marques")
book4 = Book("Python Crash Course", "Eric Mathhes")

#Create  a library Object and add books
library = Library()

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)

#Display collection
library.display_books()

#Borrow a book

library.borrow_book("Animal Farm")

library.display_books()

# Try borrowing it again

library.borrow_book("Animal Farm")

#return the book

library.return_book("Animal Farm")
library.display_books()