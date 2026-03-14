#palindrome number checker

class Palindrome:
    def __init__(self,num):
        self.num=num
    def is_palindrome(self):
        temp=self.num
        reverse=0
        while temp>0:
            digit=temp%10
            reverse=reverse*10+digit
            temp=temp//10
        if self.num==reverse:
            print(self.num,"is a Palindrome number")
        else:
            print(self.num,"is not a Palindrome number")

number=int(input("Enter a number to  check:"))
obj=Palindrome(number)
obj.is_palindrome()
    
