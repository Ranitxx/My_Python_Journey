
#Write a Python program to take a list of numbers as input, convert it into a tuple, and then store each number and
#its square in a dictionary.
l=[]
n=int(input("Enter  the size of the list:"))
print("Enter numbers: ")
for i  in range(0,n):
    z=int(input())
    l.append(z)
l_t=tuple(l)
square_dict={}
for z in l_t:
    square_dict[z]=z**2
print("Dictionary of numbers and theirr squares:",square_dict)

