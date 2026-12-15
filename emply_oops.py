"""
Define a employee class with attributes role, department, & salary.
this class also have showDetails() method.

create an engineer class that inherits properties from Employee &
has additional attributes: name & age.
"""

#defining class Employee
class Employee :
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary
        
    #showDetails method    
    def showDetails(self):
        role1 = self.role
        print("The respected Employee role is: ", role1)     #also here we can directly write self.role
        dept = self.department
        print("The respected Employee department is: ", dept)
        sal = self.salary
        print("The respected Employee salary is: ", sal)
        
        
#creating child class of Employee    
class Engineer(Employee) :
    def __init__(self, role, department, salary, name, age):
        super().__init__(role, department, salary)
        self.name = name
        self.age = age

#taking input from user        
name = input("Enter the employee name: ")
age = input("Enter the empolyee age: ")
role = input("Enter the employee role: ")
department = input("Enter the employee department: ")
salary = input("Enter the employee salary: ")


#creating object and printing
Employee1 = Engineer(role, department, salary, name, age)
Employee1.showDetails()
Employee1.showDetails()
print("=======================")
print("The employee name: ", Employee1.name)
print("The empolyee age: ", Employee1.age)
print("The employee details are: ")
Employee1.showDetails()
