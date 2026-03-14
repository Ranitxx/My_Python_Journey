#Write a Python program to reverse a list without using the built-in reverse() function.
l=[]
n=int(input("Enter the  size of the list: "))
print("Enter numbers: ")
for  i in  range(0,n):
    z=int(input())
    l.append(z)

print(l[::-1])

