#parent class
class User():
    def __init__(self,a,b):
        self.name = a
        self.pwd = b
    def login(self):
        print("Login Successfull"+ self.name)
    def register(self):
        print("Registration Successfull"+ self.name)

#child class
class Student(User):
    def greet(self):
        print("Welcome Student" + self.name)

class Faculty(User):
    def greet(self):
        print("Welcome Faculty" + self.name)

u1 = User("Ankitha","12345")
u1.login()

s1 = Student("anvii","123")
s1.greet()

f1 = Faculty("Vishank","abcd")
f1.greet()

#self is a keyword used to transfer data from one obj to another
#inheritance - transferring data from parent to child
#types of inheritance (4 types)
#1) single inheritance - 1 parent 1 child
#2) multilevel inheritance - 1 grandparent 1 parent 1 child
#3) multiple inheritance - 2 parent 1 child
#4) hirarchial inheritance - 1 parent 2 child


#parent class = base class, super class
#child class = sub class, derived class