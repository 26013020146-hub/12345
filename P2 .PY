#python calculator

# The calculator example is kept here for reference and is currently disabled.
# It reads two numbers, applies a basic arithmetic operator, and prints the result.
operator= input("Enter your operator (+ - * / ): ")
# Ask the user which arithmetic operation should be performed.
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))

if operator == "+":
    print('your answer is: ')
    print(num1 + num2)

elif operator == "-":
    print('your answer is: ')
    print(num1 - num2)

elif operator == "*":
    print('your answer is: ')
    print(num1 * num2)   

elif operator == "/":
    # Display both division orders so the user can compare the results.
    print('first/second')
    print('your answer is: ')
    print(round(num1 / num2))
    print('second/first')
    print('your answer is: ')
    print(round(float(num2 / num1),5))

else:
    print(f"The operator {operator} is not valid")