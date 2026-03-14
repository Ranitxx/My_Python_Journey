#Write a program to input a number. Check and display whether it is a Niven number or not.

def niven(num):
    s=0
    for i  in range(1,num+1):
        s+=num%10
        num=num//10
    if num%s==0:
        return True
    else:
        return False
n=int(input("Enter a number:"))
if niven(n):
    print(n,"is a Niven number:")
else:
    print(n,"is not a Niven number")
        
        
