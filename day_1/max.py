number = int(input("Enter a number: "))

if number % 5 == 0:
    print(number, "is a multiple of 5.")
else:
    print(number, "is not a multiple of 5.")


# Example outputs:
#
# Example 1
# Input:
# Enter a number: 25
# Output:
# 25 is a multiple of 5.
#
# Example 2
# Input:
# Enter a number: 42
# Output:
# 42 is not a multiple of 5.
#
# Example 3
# Input:
# Enter a number: 0
# Output:
# 0 is a multiple of 5.
#
# Explanation:
# A number is a multiple of 5 if dividing it by 5 leaves remainder 0.
# We check that using:
# number % 5 == 0
