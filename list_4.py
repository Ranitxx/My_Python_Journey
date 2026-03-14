l=[]
n=int(input("Enter the size of the list: "))
for i in  range(0,n):
    e=int(input("Enter an element: "))
    l.append(e)
l_2=[]
for e in l:
    if e not in l_2:
        l_2.append(e)
print("list without any  duplicate is:",l_2)
