# wap using function which  convert inches to  cm

def in_to_cm(inch):
    return inch * 2.54

n=int(input("Enter value in inches: "))
print(f"The corresponding value in cms is: {in_to_cm(n)}")
