# This program demonstrates manually raising an exception using the 'raise' keyword.
# If the user enters an age of 0 or less, it raises a ValueError; otherwise it checks
# whether the user is eligible to vote (18 or older).

age = int(input("Enter  your age: "))  # Read age as an integer

if age <= 0:  # Reject invalid zero or negative ages
    raise ValueError("Invalid age") # aslo use exception, it's is for all error

else:  # Valid age: check voting eligibility
    if age >= 18:
        print("You can vote")
    else:
        print("You can not vote")