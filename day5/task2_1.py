class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)  # call Person's __init__ to set name and age
        self.course = course  # new attribute for Student
    
    def study(self):  # new method for Student
        print(f"{self.name} is studying {self.course}")

# Testing
s1 = Student("Riya", 20, "Computer Science")
s2 = Student("Aman", 19, "Data Science")

s1.info()   # inherited from Person
s1.study()  # own method

s2.info()
s2.study()