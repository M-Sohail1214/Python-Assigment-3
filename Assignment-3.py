# Function to check if a number is prime
def is_prime(num):
    if num <= 1:   # 0 and 1 are not prime
        return False
    for i in range(2, num):   # check divisibility from 2 to num-1
        if num % i == 0:
            return False
    return True

# Take user input
number = int(input("Enter a number: "))

# Check and print result
if is_prime(number):
    print(f"{number} is a Prime number.")
else:
    print(f"{number} is NOT a Prime number.")
