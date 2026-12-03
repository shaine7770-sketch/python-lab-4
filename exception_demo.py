# Return the quotient for a valid divisor and raise the lab's error for zero.
def safe_divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    for numerator, divisor in ((10, 2), (10, 0)):
        try:
            result = safe_divide(numerator, divisor)
            print(f"{numerator} / {divisor} = {result:g}")
        except ValueError as error:
            print(f"Division error: {error}")
        finally:
            print("Division operation completed")

    # This exercise uses a generic handler to demonstrate catching Exception.
    try:
        int("abc")
    except Exception as error:
        print(f"Conversion error ({type(error).__name__}): {error}")
