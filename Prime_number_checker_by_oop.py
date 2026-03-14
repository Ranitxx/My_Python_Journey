class PrimeChecker:
    def __init__(self,number):
        self.number=number
    def is_prime(self):
        c=0
        for i in range(1,self.number+1):
            if self.number%i==0:
                c+=1
            if c==2:
                return True
            else:
                return False
num=int(input("Enter a number:"))
obj=PrimeChecker(num)
print(obj.is_prime())
 
