#Accept two positive integers 'm' and 'n', where m is less than n. Display the number of composite magic
#integers that are in the range between m and n (both inclusive) and output them along with frequency,

def is_composite(n):
    if n < 4:
        return False
    for i in range(2, n):
        if n % i == 0:
            return True
    return False

def is_magic(n):
    while n > 9:
        s = 0
        while n > 0:
            s += n % 10
            n //= 10
        n = s
    return n == 1

def is_magic_composite(n):
    return is_composite(n) and is_magic(n)

x = int(input("Enter a number: "))
if is_magic_composite(x):
    print(x, "is a magic composite number")
else:
    print(x, "is not a magic composite number")
    


        
        
            
