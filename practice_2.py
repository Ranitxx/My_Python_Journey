#Rectangle using constructor
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length*self.breadth
    def perimeter(self):
         return 2*(self.length + self.breadth)
        
   
r=Rectangle(5,5)
print(r.area())
print(r.perimeter())
