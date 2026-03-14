#S = 1^2/a + 3^2 / a^2 + 5^2 / a^3

# Function to calculate the sum of the series
def series_sum(a):
    s = 0
    num = 1   # starting numerator (1)
    for i in range(1, 4):   # for 3 terms
        term = (num ** 2) / (a ** i)
        s += term
        num += 2   # next odd number
    return s

# Main program
a = float(input("Enter the value of a: "))
result = series_sum(a)
print("The sum of the series is:", result)
