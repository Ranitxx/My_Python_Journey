l_1=[]
l_2=[]
n1=int(input("Enter the size of the  list: "))
for i in range(0,n1):
    e=int(input("Enter the numbers: "))
    l_1.append(e)
n2=int(input("Enter the size of the  list: "))
for i in range(0,n2):
    z=int(input("Enter the numbers: "))
    l_2.append(z)
merged_lst=l_1+l_2
print("Merged  list is: ",merged_lst)
