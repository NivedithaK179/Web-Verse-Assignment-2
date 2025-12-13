class Employee:
    employee_count = 0

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        Employee.employee_count = Employee.employee_count+1

    @classmethod
    def total_employees(cls):
        return cls.employee_count

    @classmethod
    def from_string(cls,inp):
        name,salary = inp.split(",")
        return cls(name,int(salary))

    def display(self):
        print(f"Name:{self.name},Salary:{self.salary}")

name1 = input("Enter employee 1 name: ")
salary1 = int(input("Enter employee 1 salary: "))
emp1 = Employee(name1,salary1)

name2 = input("Enter employee 2 name: ")
salary2 = int(input("Enter employee 2 salary: "))
emp2 = Employee(name2,salary2)

details = input("Enter employee 3 details (Name,Salary): ")
emp3 = Employee.from_string(details)

emp1.display()
emp2.display()
emp3.display()

print("Total Employees:", Employee.total_employees())