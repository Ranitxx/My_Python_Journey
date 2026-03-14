#adam  number
def reverse(num):
    return int(str(num)[::-1])
def adam_number(num):
    square=num*num
    r=reverse(num)
    square_reverse=r*r
    return reverse(square)==square_reverse
n=int(input("Enter a number: "))
if adam_number(n):
    print(n,"is an adam number")
else:
    print(n,"is not an  adam number")
