#User defined functions
# This program shows how to define and call user-defined functions:
# 1. A function without arguments (greeting)
# 2. A function with one argument (greeting_someone)
# 3. A function that checks if a number is zero, even, or odd (even_odd)
# 4. A simple calculator function using +, -, *, %, / (calculator)

#function is created 
def greeting():
    print("Hello, good morning everyone")
    print("it's a wonderfull day")

#calling the function
greeting()

#User defined functions with argument

def greeting_someone(name):
    print(f"{name} good morning \n""its a wonderfull day"  )

#calling function with argument
greeting_someone("Ankit")

# user define fuction with argumnt finding even odd 

# input from user
number = int(input("Enter your number: "))
def even_odd(number): # define function with argument 
    if  number ==0: # this if elif and else block check the no.
        print("number is zero")
    elif number % 2 ==0:  # divisible by 2 means even
        print("even")
    else:  # otherwise it is odd
        print("odd")

# number = int(input("Enter your number: ")) # is line can be written here without any error

# calling function
even_odd(number)

# calculator with the help of user define function 

num1 = int(input("Enter your 1st number: "))  # Take first integer from user
num2 = int(input("Enter your 2nd number: "))  # Take second integer from user
operator = input("Enter  your operator(+,-,*,%,/): ")  # Take arithmetic operator
def calculator(num1,num2,operator):  # Perform calculation based on operator
        if operator == "+": 
            print(num1 + num2) 
        elif operator == "-":
             print(num1 - num2)
        elif operator == "*":
             print(num1 * num2)
        elif operator == "%":
             print(num1 % num2)
        elif operator == "/":
             print(num1 / num2)
        else:
             print("Enter  valid operator")  # Shown when operator is not recognized

# calling function
calculator(num1,num2,operator)