#twisted prime
def prime(num):
    c=0
    for  i in range(1,num+1):
        if num%i==0:
            
            c=c+1
    if c==2:
        return True
    else:
        return False
def reverse(num):
    return int(str(num)[::-1])
def twisted_prime(num):
    if prime(num):
        r=reverse(num)
        if prime(r):
            return "Twisted Prime"
        else:
            return "not Twisted Prime"
    else:
        return "not Twisted Prime"
n=int(input("Enter a number to  check: "))
print(twisted_prime(n))
