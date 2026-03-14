#count occurence of each  element
l=[]
n=int(input("Enter the number of elements for the list:"))
for _ in  range(n):
    ele=int(input("Enter an element:"))
    l.append(ele)
occurences={}
for ele in l:
    if ele in  occurences :
        occurences[ele]+=1
    else:
        occurences[ele]=1
print("Count of occurences:",occurences)
