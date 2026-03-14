#Given an integer x, return True if x is a palindrome, and False otherwise.
class Solution:
    def __init__(self,num):
        self.num=num
    def palindrome(self):
        str_num=str(self.num)
        if str_num==str_num[::-1]:
            return True
        else:
            return False
x=int(input("Enter a number to  check: "))
obj=Solution(x)
result=obj.palindrome()
print("Is palindrome?",result)

