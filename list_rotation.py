#Rotate a list
l=[]
n=int(input("Enter the number  of elements in  thee list: "))
for i in range(n):
    ele=int(input("Enter elements: "))
    l.append(ele)
print("Original  list:",l)
k=int(input("Enter the number of position  to  rotate:"))
direction=input("Enter the direction (left/right): ").lower()
if direction =="left":
    rotation=l[k:]+l[:k]
    #lst[k:] → gives all elements from index k to end
    #lst[:k] → gives the first k elements.
elif direction =="right":
    rotation=l[-k:]+l[:-k]
    #lst[-k:] → gives the last k elements.
    #lst[:-k] → gives the rest of the elements (everything except last k)
else:
    rotation=l
    print("Invalid direction.")
print("Rotated listt  is :",rotation)

                                   
