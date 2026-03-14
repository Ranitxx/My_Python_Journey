class StringInput:
    def get_string(self):
        self.text=input("Enter a string: ")
class StringOperation(StringInput):
    def uppercase(self):
        print("Uppercase: ", self.text.upper())
    def lowercase(self):
        print("Lowercase: ", self.text.lower())
class AdvancedStringOperation(StringOperation):
    def reverse_string(self):
        print("Reverrsed string is: ",self.text[::-1])
    def count_vowels(self):
        vowels="aeiouAEIOU"
        c=0
        for  ch in self.text:
            if ch in  vowels:
                c=c+1
        print("Number of vowels: ",c)
obj=AdvancedStringOperation()
obj.get_string()
obj.uppercase()
obj.lowercase()
obj.reverse_string()
obj.count_vowels()
            
        
