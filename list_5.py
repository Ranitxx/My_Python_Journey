l=[]
n=int(input("Enter the size of the list: "))
for i in range(0,n):
    e=int(input("Enter an  element: "))
    l.append(e)
for i in range(len(l)):
    for j   in range(0,len(l)):
        if l[i]<l[j]:
            l[i],l[j]=l[j],l[i]
print("Sorted list:",l)
