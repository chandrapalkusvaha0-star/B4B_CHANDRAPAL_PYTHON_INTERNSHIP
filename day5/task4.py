class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary # private

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print("Salary increased")
        else:
            print("Error: Salary cannot be decreased")

emp = Employee("Riya", 50000)
print("Current salary:", emp.get_salary())
emp.set_salary(60000) # valid
emp.set_salary(40000) # invalid
print("Final salary:", emp.get_salary())