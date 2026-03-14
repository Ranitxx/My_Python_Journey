#Merge two lists into one.
l_1=[]
n1=int(input("Enter the size of the list: "))
print("Enter numbers: ")
for i in range(0,n1):
    z_1=int(input())
    l_1.append(z_1)
l_2=[]
n2=int(input("Enter the size of the list: "))
print("Enter numbers: ")
for i in range(0,n2):
    z_2=int(input())
    l_2.append(z_2)
l_3=l_1+l_2
print("Merged list is: ",l_3)
