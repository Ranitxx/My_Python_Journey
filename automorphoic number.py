n=int(input("Enter a number: "))
c=0
x=n
while n>0:
    c+=1
    n=n//10
sq=x*x
l=sq%10**c
if l==x:
    print("Automorphic number")
else:
    print("Not automorphic number")
