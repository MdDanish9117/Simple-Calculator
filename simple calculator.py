# python program to create a simple calculator


# 3 steps to build calculator program
# 1. Functions for operations
# 2. user input
# 3. print result

# step-1 create functions:::

# Function to add two numbers

def add(num1,num2):
    return num1 + num2

# Function to substract two numbers
def sub(num1,num2):
    return num1 - num2

# Function to multiply two numbers
def mul(num1,num2):
    return num1 * num2


# Function to divide two numbers
def div(num1,num2):
    return num1 / num2

# Function to average two numbers
def avg(num1,num2):
    return (num1 + num2) / 2


# step-2 user input :::
print("Please select a operations:\n" "1.Addition\n" "2.Subtraction\n" "3.Multiply\n" "4.Division\n" "5.Average\n")


select=int(input("Select a operations from 1,2,3,4,5: "))
number1=int(input("Enter first number: "))
number2=int(input("Enter second number: "))




# step- 3 print the result

if select == 1:
    print("Sum of two number is : ", add(number1,number2)),

elif select == 2:
    print("Subtract of two number is : ", sub(number1,number2)),
elif select == 3:
    print("Multiply of two number is : ", mul(number1,number2)),

elif select == 4:
    print("Division of two number is : ", div(number1,number2)),

elif select == 5:
    print("Average of two number is : ", avg(number1,number2)),

else:
    print("Invalid operation!! plz Try Again!")







