#prime triplets
def prime(num):
    c=0
    for i in range(1,num+1):
        if num%i==0:
            c=c+1
        if c==2:
            return True
        else:
            return False
n=int(input("Enter a number:"))
if prime(n)==True and  prime(n+2)==True and prime(n+6)==True:
    print("Prime triplets")
else:
    print("not Prime triplets")
