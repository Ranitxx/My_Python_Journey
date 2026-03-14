#Sort a list without using sort().
l=[]
n=int(input("Enter the size of the list: "))
print("Enter numbers: ")
for i  in range(0,n):
    z=int(input())
    l.append(z)
for i in range (len(l)):
    for j in range(0,len(l)):
        if l[i]<l[j]:
            l[i],l[j]=l[j],l[i]
print("Sorted list: ",l)
            
        
