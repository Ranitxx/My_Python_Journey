a=int(input("Enter  first number: "))
b=int(input("Enter second number: "))
c=int(input("Enter third number: "))
if (a==b and b==c):
    print("All  numbers are equal!")
else:
    if (a>b and a>c):
        print("The greatest  number is: ",a)
    elif (b>a and b>c):
        print("The  greatest  number is: ",b)
    else:
        print("The greatest number is: ",c)
if(a>0 and b>0 and c>0):
    print("All positive numbers")
elif(a<0 and b<0 and c<0):
    print("All negative numbers")
else:
    print("Mixed numbers")
            
