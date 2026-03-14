#check  whether the list is palindrome


lst4 = []
n = int(input("Enter the number of elements for the list: "))
for _ in range(n):
    elem = int(input("Enter an element: "))
    lst4.append(elem)
    is_palindrome = True
for i in range(len(lst4) // 2):
    if lst4[i] != lst4[-i - 1]:
        is_palindrome = False
        break
print("Is palindrome:", is_palindrome)




