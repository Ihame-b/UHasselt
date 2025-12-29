##Write a program that asks the user for numbers until they enter 0. Then print the largest number entered.

# Initialize a variable to store the largest number
# We start with None because we haven't seen any numbers yet
largest = None

while True:
    number = int(input("Enter a number (0 to stop): "))

    # If user enters 0 → stop the loop (unbounded iteration ends)
    if number == 0:
        break

    # Update the largest number
    if largest is None or number > largest:
        largest = number

# Print result
print("The largest number you entered is:", largest)