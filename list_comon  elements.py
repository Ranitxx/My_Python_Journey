#common  elements in a list
l1=[]
l2=[]
n1=int(input("Enter the  number of elements for the first list: "))
for _  in range(0,n1):
    ele=int(input("Enter elements: "))
    l1.append(ele)
n2=int(input("Enter the  number of elements for the first list: "))
for _  in range(0,n2):
    ele=int(input("Enter elements: "))
    l2.append(ele)
common_l=[]
for ele in l1:
    if ele in  l2 and ele not in common_l:
        common_l.append(ele)
print("commom elements are :"
,common_l)    
