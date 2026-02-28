# Fibonacci Series using Recursion

# Recursive function
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Taking input from user
terms = int(input("Enter the number of terms: "))

# Check if input is valid
if terms <= 0:
    print("Please enter a positive integer.")
else:
    print("Fibonacci Series:")
    for i in range(terms):
        print(fibonacci(i), end=" ")