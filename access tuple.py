#accessing elements
print("Access elements")
numbers=[]
n=int(input("Enter the number of elements in  the tuple: "))
for i in range(0,n):
    num=int(input("Enter   numbers: "))
    numbers.append(num)
numbers_tuple=tuple(numbers)
if len(numbers_tuple)>=5:
    print("Third element:",numbers_tuple[2])
else:
    print("Tuple does not have enough  elements.")
    
