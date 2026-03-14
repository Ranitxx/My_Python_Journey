n=int(input("Enter  a  number :"))
s=0
m=1

while(n>0):
    l_d=n%10
    s=s+l_d
    m=m*l_d
    n=n//10
if s==m:
    print("Spy number")
else:
    print("Not spy  number")
