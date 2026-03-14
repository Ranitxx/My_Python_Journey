num=int(input("Enter a number: "))
temp=num
s=0
m=1
while temp>0:
    d1=temp%10
    s=s+d1
    m=m*d1
    temp=temp//10
if(s+m==num):
    print("Special number")
else:
    print("Not a Special number")


              
