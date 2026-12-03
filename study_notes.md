# Lab 4 study notes

## Part 1 — Functions

- A **parameter** is a name in a function definition. In `greet_user(name="")`, `name` is the parameter and the empty string is its default. In `greet_user("Shaine")`, `"Shaine"` is the argument.
- `print()` displays a value. `return` hands a value back to the caller. I can store `add_two_numbers(7, 3)` in `total` or use `is_even(4)` directly inside a formatted string.
- Parameters such as `a` and `b` are local to the function call. A variable defined at the top level of the script is global to that module. Passing arguments lets the calculator functions work with whatever numbers the caller supplies.
- `calculate()` uses `if/elif` to choose an operation. The main program catches `ValueError` from invalid numeric input and `ZeroDivisionError` from dividing by zero.

## Part 2 — Tuples and dictionaries

- A **tuple** stores an ordered collection. Index `0` gets the first item, and index `-1` gets the last. Assigning to `months[0]` raises `TypeError` because tuple items cannot be replaced.
- A **dictionary** stores key-value pairs. Assigning a value to a new key adds an entry. Assigning a value to an existing key updates it. `.items()` lets a loop read each key and value together.
- The course dictionary uses course names as keys and tuples of grades as values. The average function divides the sum by the number of grades. An empty tuple causes a `ZeroDivisionError`, which the function catches and handles by returning `None`. Checking `average is None` lets a real average of zero print normally.

## Part 3 — Exceptions

- `try` runs code that might raise an exception. `except` handles a matching exception. `finally` runs after the attempt whether it succeeds or raises an exception.
- `safe_divide()` deliberately raises a `ValueError` for a zero divisor. The caller catches it, prints the error message, and runs the completion message in `finally`.
- `int("abc")` also raises a `ValueError`. The lab demonstrates catching it with `except Exception`. When you know the expected error, naming its specific type makes the handler more precise.

## Quick review

1. What does `greet_user()` print when called without an argument? **Hello! Welcome!**
2. What does `get_average_grade(())` return? **`None`.**
3. Does the `finally` block run after both `safe_divide(10, 2)` and `safe_divide(10, 0)`? **Yes.**
