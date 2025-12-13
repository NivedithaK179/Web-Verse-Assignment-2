class Employee:
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    @classmethod
    def total_employees(cls):
        return cls.employee_count

    @classmethod
    def from_string(cls, data):
        name, salary = data.split(",")
        return cls(name, int(salary))

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("------------------")


emp1 = Employee("Amit", 30000)
emp2 = Employee("Riya", 40000)
emp3 = Employee.from_string("Karan,50000")

emp1.display()
emp2.display()
emp3.display()

print("Total Employees:", Employee.total_employees())

