#Write a Python program to input a list of integers and print a new list containing only even numbers.
# Create an empty list
l = []

# Input size of the list
n = int(input("Enter the size of the list: "))

# Take list elements from user
for i in range(n):
    z = int(input("Enter number: "))
    l.append(z)

# Make a new list with only even numbers
even_list = []
for num in l:
    if num % 2 == 0:
        even_list.append(num)

# Print the new list
print("Original list:", l)
print("List of even numbers:", even_list)
