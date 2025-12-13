class Employee:
    emp_count = 0  

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.emp_count += 1

    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    @classmethod
    def total_employees(cls):
        print(f"Total employees: {cls.emp_count}")



emp1 = Employee("Joy", 50000)
emp2 = Employee("Mary", 60000)
emp3 = Employee("Alice", 55000)


emp1.display()
emp2.display()
emp3.display()



Employee.total_employees()
