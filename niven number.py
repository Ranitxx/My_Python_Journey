n=int(input("Enter  a number: "))
x=n
s=0
while(n>0):
    l_d=n%10
    s=s+l_d
    n=n//10
if (x%s==0):
    print("Niven number")
else:
    print("Not niven number")
