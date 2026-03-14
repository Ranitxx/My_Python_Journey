#1. Tuple Indexing & Slicing
#Write a Python program that takes a tuple of numbers (10, 20, 30, 40, 50) and:
#Prints the first element
#Prints the last element
#Prints a slice from index 1 to 3
print("A  user input tuple")
numbers=[10,20,30,40,50]
numbers_tuple=tuple(numbers)
print("First element is:",numbers_tuple[0])
print("Last element is:",numbers_tuple[4])
sliced_tuple=numbers_tuple[1:4]
print("Sliced tuple is:",sliced_tuple)
