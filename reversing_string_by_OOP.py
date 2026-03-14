#reverse a string ussing class
class ReverseString:
    def __init__(self,text):
        self.text=text
    def reverse(self):
        return self.text[: : -1]
s=input("Enter a string: ")
obj=ReverseString(s)
print("The reverse string is :",obj.reverse())
