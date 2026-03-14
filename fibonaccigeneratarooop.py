class Fibonacci:
    def __init__(self,num):
        self.num=num
    def generate(self):
        a,b=0,1
        if self.num<=0:
            print("Please enter a postive number")
            return
        print("Fibonacci Sequence:")
        for i in  range(self.num):
            print(a,end=" ")
            a,b=b,a+b
n=int(input("Enter the number of terms: "))
obj=Fibonacci(n)
obj.generate()
        
