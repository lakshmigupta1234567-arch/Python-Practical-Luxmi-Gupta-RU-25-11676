
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 3
# Question: 3.2
# Program: University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


# Full Time Employee
class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary,
                 hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


# Part Time Employee
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


# Intern Employee
class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


# Create employee objects
employees = []

e1 = FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000)
e2 = PartTimeEmployee(102, "Priya", "HR", 500, 40)
e3 = Intern(103, "Aman", "Finance", 10000, 90)

employees.append(e1)
employees.append(e2)
employees.append(e3)

# Payroll Report
total = 0

print("\n--- MONTHLY PAYROLL REPORT ---")

for emp in employees:
    emp.display_info()
    salary = emp.calculate_salary()

    print("Monthly Salary:", salary)
    print("----------------------")

    total += salary

print("Total Expenditure:", total)
