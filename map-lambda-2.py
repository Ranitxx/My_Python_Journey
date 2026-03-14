numbers=list(map(int,input("Enter numbers: ").split()))
positive_numbers=list(map(lambda x:abs(x),numbers))
print("Positive number list is:",positive_numbers)
