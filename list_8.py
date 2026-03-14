#Write a Python program to remove duplicates from a list while preserving the original order.
l_1=[]
n=int(input("Enter the size of the list: "))
print("Enter numbers: ")
for i  in range(0,n):
    z=int(input())
    l_1.append(z)
l_2=[]
for item in l_1:
    if  item not in l_2:
        l_2.append(item)
print("Original list is: ",l_1)
print("Duplicate list is: ",l_2)

