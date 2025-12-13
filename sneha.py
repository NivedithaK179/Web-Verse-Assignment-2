class Employee:
    employee_count = 0 

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    @classmethod
    def total_employees(cls):
        print(f"Total employees: {cls.employee_count}")

    @classmethod
    def from_string(cls, emp_str):
        name, salary = emp_str.split(",")
        return cls(name, float(salary))



employees = []


for i in range(2):
    name = input(f"Enter name of employee {i+1}: ")
    salary = float(input(f"Enter salary of employee {i+1}: "))
    employees.append(Employee(name, salary))


emp_str = input("Enter employee details in 'Name,Salary' format: ")
employees.append(Employee.from_string(emp_str))


print("\nEmployee Details:")
for emp in employees:
    emp.display()


Employee.total_employees()
