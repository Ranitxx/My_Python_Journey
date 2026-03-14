#Find the common elements between two lists.
l1=[]
n1=int(input("Enter the size of the list: "))
print("Enter the numbers:")
for i in  range(0,n1):
    z1=int(input())
    l1.append(z1)
l2=[]
n2=int(input("Enter the size of the list: "))
print("Enter the numbers:")
for i in range(0,n2):
    z2=int(input())
    l2.append(z2)
l3=[i in l1 and  l2]
print("Common elements are: ",i)
