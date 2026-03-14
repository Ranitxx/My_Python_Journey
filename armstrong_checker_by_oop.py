#Armstrong number checker
class Armstrong:
    def __init__(self,number):
        self.number=number
    def is_armstrong(self):
        temp=self.number
        digits=len(str(self.number))
        total=0
        while temp>0:
            digit=temp%10
            total=total+digit**digits
            temp=temp//10
        if total==self.number:
            print(self.number,"is a Armstrong  number")
        else:
            print(self.number,"is not a Armstrong number")
num=int(input("Enter a number:"))
obj=Armstrong(num)
obj.is_armstrong()
