# Simplecalculator
number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))
op = input("Enter operation (+, -, *, /): ")
if op == "+":
    result = number1 + number2
elif op == "-":
    result = number1 - number2
elif op  == "*":
    result = number1 * number2
elif op  == "/":
    if number2 != 0:
        result = number1 / number2
    else:
        result = "Error: Division by zero is not possible"
else:
    result = "Invalid operation."

# Display result
print("Result:", result)