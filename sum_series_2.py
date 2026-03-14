#x - x2/3 + x3/5 - x4/7 + …. to n terms
def series_sum(x,n):
    s=0
    denom=1
    for i in range(1,n+1):
        term=(x**i)/denom
        if i%2==0:
            s-=term
        else:
            s+=term
        denom+=2
    return s
x=float(input("Enter the value of x: "))
n=int(input("Enter the number of terms (n): "))
result=series_sum(x,n)
print("The sum of the series is: ",result)
