#Swap the first and last element in a list.
l=[]
n=int(input("Enter the size of the list: "))
print("Enter numbers: ")
for i in range(0,n):
    z=int(input())
    l.append(z)
print("Original list:",l)
l[0],l[-1]=l[-1],l[0]
print("List after swapping:",l)
 
    
    
