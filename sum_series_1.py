#Write a program to find the sum of the given series:
#S = a + a2 / 2 + a3 / 3 + …… + a10 / 10

# Function to calculate the sum of the series
def series_sum(a):
    s = 0
    for i in range(1, 6):
        term = (a ** i) / i   # Each term of the series
        s += term             # Add term to sum
    return s

# Main part of the program
a = float(input("Enter the value of a: "))
result = series_sum(a)
print("The sum of the series is:", result)

