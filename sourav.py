class Employee:
    # class variable
    employee_count = 0

    # normal constructor
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    # class method to return total employees
    @classmethod
    def total_employees(cls):
        return cls.employee_count

    # alternate constructor using class method
    @classmethod
    def from_string(cls, data):
        name, salary = data.split(",")
        return cls(name, int(salary))

    # method to display employee details
    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("------------------")


# Creating employees using normal constructor
emp1 = Employee("Amit", 30000)
emp2 = Employee("Riya", 40000)

# Creating employee using from_string() method
emp3 = Employee.from_string("Karan,50000")

# Display employee details
emp1.display()
emp2.display()
emp3.display()

# Display total number of employees
print("Total Employees:", Employee.total_employees())
