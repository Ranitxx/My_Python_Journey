#create a student class with  name and marks
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print("Name: ",self.name)
        print("Marks: ",self.marks)
s1=Student("Ranit" , 93)
s1.display()
