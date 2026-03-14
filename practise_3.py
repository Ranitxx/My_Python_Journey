#class variable vs instance  available
class Employee:
    company="MicroSoft"
    def __init__(self,emp_id,salary):
        self.emp_id=emp_id
        self.salary=salary
e1=Employee(101,400000)
e2=Employee(102,500000)
print(e1.company, e1.emp_id, e1.salary)
print(e2.company, e2.emp_id, e2.salary)
