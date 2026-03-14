
# Program to calculate S = a + a^2/2 + a^3/3 + ... + a^10/10

# Input value of a
a = float(input("Enter the value of a: "))

# Initialize sum
sum_series = 0

# Loop from 1 to 10
for i in range(1, 11):
    term = (a ** i) / i   # a^i / i
    sum_series += term    # Add term to sum

# Display result
print("Sum of the series is:", sum_series)
