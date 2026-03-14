#Write a Python program to take a list of numbers from the user and print the sum and average of the numbers.
l=[]
n=int(input("Enter the size of the list: "))
for i  in  range(0,n):
    z=int(input("Enter numbers: "))
    l.append(z)
sum_l=sum(l)
print("Sum  of list: ", sum_l)
avg_l=sum(l)/len(l)
print("Average of list  elements:",avg_l)
    
