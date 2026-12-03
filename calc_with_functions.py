from math import isfinite


# Each operation returns a result for the two numbers it receives.
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


# Use the operator to choose which function handles the calculation.
def calculate(a, b, op):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)
    else:
        print("Error: Choose +, -, *, or /.")
        return None


if __name__ == "__main__":
    # float() raises ValueError when the entered text cannot be converted.
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))
    except ValueError:
        print("Error: Enter two valid numbers.")
    else:
        if not (isfinite(first) and isfinite(second)):
            print("Error: Enter two finite numbers.")
        else:
            operation = input("Choose an operation (+, -, *, /): ").strip()

            # The division error reaches this handler through calculate().
            try:
                result = calculate(first, second, operation)
            except ZeroDivisionError:
                print("Error: Cannot divide by zero.")
            else:
                if result is not None:
                    print(f"{first:g} {operation} {second:g} = {result:g}")
