class Student:
    def __init__(self,marks1,marks2,marks3):
        self.m1=marks1
        self.m2=marks2
        self.m3=marks3
class Result(Student):
    def total(self):
        return self.m1+self.m2+self.m3
    def average(self):
        return (self.m1+self.m2+self.m3)/3
    def cal_result(self):
        avg=self.average()
        if avg>=40:
            return "Pass"
        else:
            return "False"
m1=int(input("Enterr the marks of sub1: "))
m2=int(input("Enter the marrks of sub2: "))
m3=int(input("Enter the marks of sub3: "))
obj=Result(m1,m2,m3)
print("Total marks: ",obj.total())
print("Average marks: ",obj.average())
print("Result is: ",obj.cal_result())
