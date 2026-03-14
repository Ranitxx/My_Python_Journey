#Write a Python program to take a list of strings and print the longest string with its length.
l=[]
n=int(input("Enter the size of the list: "))
print("Enter  the strings: ")
for i  in range(0,n):
    z=input()
    l.append(z)
longest=l[0]
for j in  l:
    if len(j)>len(longest):
        longest=j
         
print("Longest string is: ",longest)
print("Length of longest string is:",len(longest))
