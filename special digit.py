#special two  digit number
a=int(input("Enter a number: "))
s=0
m=1
if a>0:
    r=a%10
    b=a/10

s=r+b
m=r*b
if s==m:
    print("The number is a special    digit number")
else:
    print("The number is not a special  digit number")
        
    


    
