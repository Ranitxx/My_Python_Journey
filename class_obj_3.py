#Convert a Roman numeral string into an integer.
class  Solution:
    def __init__(self,roman):
        self.roman=roman

    def roman_to_int(self):
        roman_values={
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        total=0
        i=0
        while  i<len(self.roman):
            current_value=roman_values[self.roman[i]]
            if i+1<len(self.roman):
                next_value=roman_values[self.roman[i+1]]
                if current_value<next_value:
                    total=total+next_value-current_value
                    i+=2
                    continue
            total=total+current_value
            i+=1
roman_str=input("Enter a Roman numeral :").upper()
obj=Solution(roman_str)
result=obj.roman_to_int()
print("integer value:",result)
                    
                        

                
            
