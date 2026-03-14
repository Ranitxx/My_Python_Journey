#2. Tuple Operations
#Write a Python program that concatenates two tuples:
#t1 = (1, 2, 3)  
#t2 = (4, 5, 6)
#and prints the final tuple. Also, repeat the first tuple twice using the * operator.
print("Concatenate tuple")
tuple1=[]
n1=int(input("Enter the number of elements for the first tuple:"))
for i in range(n1):
    ele=int(input(f"Enter element {i+1} for the first tuple:"))
    tuple1.append(ele)
tuple1=tuple(tuple1)
tuple2=[]
n2=int(input("Enter the number of elements for the second tuple:"))
for i in range(n2):
    ele=int(input(f"Enter element {i+1} for the first tuple:"))
    tuple2.append(ele)
tuple2=tuple(tuple2)
concatenated_tuple=tuple1+tuple2
print("Concatenated tuple:",concatenated_tuple)
repeat_tuple=tuple1*2
print("Repeat tuple is:",repeat_tuple)

