# write a recursive function to  calculate the sum 
# of first n natural  numbers

def sum(n):
    if (n==1):
        return 1
    else:
        return sum(n-1)+n
n=int(input("Enter the range: "))
print(f"The sum  is: {sum(n)}")