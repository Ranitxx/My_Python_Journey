#prime adam number
def reverse(num):
    return int(str(num)[::-1])
def prime(num):
    c=0
    for i in range(1,num+1):
        if num%i==0:
            c+=1
        if c==2:
            return True
        else:
            return False
def adam_number(num):
    square=num*num
    r=reverse(num)
    square_reverse=r*r
    return reverse(square)==square_reverse
def p_adam(m,n):
    prime_adam=[]
    for i  in range(m,n+1):
        if prime(i) and adam_number(i):
            prime_adam.append(i)
        return prime_adam
m=int(input("Enter a number: "))
n=int(input("Enter a number:" ))
if m>=n:
    print("Invalid input")
else:
    result=p_adam(m,n)
    print("prime adam  numbers are: ",result)
    print("frequency:",len(result))

