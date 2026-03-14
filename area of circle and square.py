def area_of_square(a):
    return a*a
def area_of_circle(r):
    return 3.14*r*r
choice=int(input("Enter your choice(1 for square/2 for  circle): "))
if choice==1:
    x=float(input("Enter a number: "))
    area=area_of_square(x)
    print(area)
elif choice==2:
    y=float(input("Enter  a number: "))
    area2=area_of_circle(y)
    print(area2)
else:
    print("invalid choice")

