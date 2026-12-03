months = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)

print(f"First month: {months[0]}")
print(f"Last month: {months[-1]}")

# Catch the error raised by trying to replace an item in a tuple.
try:
    months[0] = "NewMonth"
except TypeError as error:
    print(f"Tuples are immutable, error: {error}")

students = {"Alice": 88, "Marcus": 92, "Priya": 85}

# A new key adds an entry. items() provides each key and value together.
students["Jordan"] = 94
print("\nStudent grades after adding Jordan:")
for name, grade in students.items():
    print(f"{name}: {grade}")

# Assigning to an existing key replaces its value.
students["Alice"] = 90
print(f"Updated grade for Alice: {students['Alice']}")

print("\nFinal student grades:")
for name, grade in students.items():
    print(f"{name}: {grade}")
