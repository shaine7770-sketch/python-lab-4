# The default empty name lets the caller omit the argument.
def greet_user(name=""):
    if name:
        print(f"Hello, {name}! Welcome!")
    else:
        print("Hello! Welcome!")


# Return the sum so the caller can store or reuse it.
def add_two_numbers(a, b):
    return a + b


# An even integer has a remainder of zero when divided by two.
def is_even(num):
    return num % 2 == 0


if __name__ == "__main__":
    greet_user("Shaine")
    greet_user()

    total = add_two_numbers(7, 3)
    print(f"7 + 3 = {total}")
    print(f"4 is even: {is_even(4)}")
    print(f"7 is even: {is_even(7)}")
