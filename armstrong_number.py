# Armstrong Number Program

# Taking input from user
number = int(input("Enter a number: "))

# Store original number
original_number = number

# Count number of digits (order n)
num_digits = len(str(number))

# Initialize sum
sum_of_powers = 0

# Calculate sum of digits raised to power n
while number > 0:
    digit = number % 10
    sum_of_powers += digit ** num_digits
    number //= 10

# Check Armstrong condition
if sum_of_powers == original_number:
    print(original_number, "is an Armstrong number.")
else:
    print(original_number, "is NOT an Armstrong number.")