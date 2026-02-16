"""
Python Programming Basics - Interactive Demo
=============================================

This file demonstrates fundamental Python concepts.
Run this file to see Python in action!

To run: python python_demo.py
"""

# =============================================================================
# 1. VARIABLES AND DATA TYPES
# =============================================================================

print("=" * 60)
print("1. VARIABLES AND DATA TYPES")
print("=" * 60)

# Variables store data
name = "Alice"              # String (text)
age = 25                    # Integer (whole number)
height = 5.6                # Float (decimal number)
is_student = True           # Boolean (True/False)

print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is Student: {is_student} (type: {type(is_student).__name__})")

# =============================================================================
# 2. BASIC OPERATIONS
# =============================================================================

print("\n" + "=" * 60)
print("2. BASIC OPERATIONS")
print("=" * 60)

# Arithmetic
x = 10
y = 3

print(f"Addition: {x} + {y} = {x + y}")
print(f"Subtraction: {x} - {y} = {x - y}")
print(f"Multiplication: {x} * {y} = {x * y}")
print(f"Division: {x} / {y} = {x / y}")
print(f"Integer Division: {x} // {y} = {x // y}")
print(f"Modulus (remainder): {x} % {y} = {x % y}")
print(f"Exponentiation: {x} ** {y} = {x ** y}")

# String operations
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name  # Concatenation
print(f"\nString concatenation: '{first_name}' + ' ' + '{last_name}' = '{full_name}'")
print(f"String repetition: 'Hi! ' * 3 = '{'Hi! ' * 3}'")

# =============================================================================
# 3. LISTS (Collections)
# =============================================================================

print("\n" + "=" * 60)
print("3. LISTS")
print("=" * 60)

# Lists store multiple items
fruits = ["apple", "banana", "orange", "grape"]
numbers = [1, 2, 3, 4, 5]

print(f"Fruits list: {fruits}")
print(f"First fruit: {fruits[0]}")           # Access by index (0-based)
print(f"Last fruit: {fruits[-1]}")           # Negative index from end
print(f"Number of fruits: {len(fruits)}")    # Length of list

# List operations
fruits.append("mango")                        # Add to end
print(f"After append: {fruits}")

fruits.remove("banana")                       # Remove specific item
print(f"After removing banana: {fruits}")

# =============================================================================
# 4. DICTIONARIES (Key-Value Pairs)
# =============================================================================

print("\n" + "=" * 60)
print("4. DICTIONARIES")
print("=" * 60)

# Dictionaries store key-value pairs
student = {
    "name": "Alice Johnson",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.8
}

print(f"Student dictionary: {student}")
print(f"Student name: {student['name']}")
print(f"Student GPA: {student['gpa']}")

# Add new key-value pair
student["year"] = "Junior"
print(f"After adding year: {student}")

# =============================================================================
# 5. CONDITIONALS (if/elif/else)
# =============================================================================

print("\n" + "=" * 60)
print("5. CONDITIONALS")
print("=" * 60)

score = 85

print(f"Score: {score}")

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")

# Comparison operators
print(f"\nComparison examples:")
print(f"score > 80: {score > 80}")
print(f"score == 85: {score == 85}")
print(f"score != 100: {score != 100}")

# =============================================================================
# 6. LOOPS
# =============================================================================

print("\n" + "=" * 60)
print("6. LOOPS")
print("=" * 60)

# For loop - iterate over a list
print("For loop - iterating over fruits:")
for fruit in ["apple", "banana", "orange"]:
    print(f"  - {fruit}")

# For loop - with range
print("\nFor loop - with range(5):")
for i in range(5):
    print(f"  Number: {i}")

# While loop
print("\nWhile loop - countdown from 5:")
countdown = 5
while countdown > 0:
    print(f"  {countdown}...")
    countdown -= 1
print("  Liftoff!")

# =============================================================================
# 7. FUNCTIONS
# =============================================================================

print("\n" + "=" * 60)
print("7. FUNCTIONS")
print("=" * 60)

# Define a function
def greet(name):
    """This function greets someone by name"""
    return f"Hello, {name}!"

# Call the function
message = greet("Bob")
print(message)

# Function with multiple parameters
def calculate_area(length, width):
    """Calculate the area of a rectangle"""
    return length * width

area = calculate_area(5, 3)
print(f"Area of 5x3 rectangle: {area}")

# Function with default parameter
def introduce(name, age=18):
    """Introduce a person with optional age"""
    return f"My name is {name} and I am {age} years old."

print(introduce("Charlie"))
print(introduce("Diana", 25))

# =============================================================================
# 8. LIST COMPREHENSIONS (Advanced)
# =============================================================================

print("\n" + "=" * 60)
print("8. LIST COMPREHENSIONS")
print("=" * 60)

# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares of 1-5: {squares}")

# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [n for n in numbers if n % 2 == 0]
print(f"Even numbers: {even_numbers}")

# =============================================================================
# 9. STRING FORMATTING
# =============================================================================

print("\n" + "=" * 60)
print("9. STRING FORMATTING")
print("=" * 60)

name = "Python"
version = 3.11

# f-strings (modern way)
print(f"I am learning {name} version {version}")

# .format() method
print("I am learning {} version {}".format(name, version))

# % operator (old way)
print("I am learning %s version %.2f" % (name, version))

# =============================================================================
# 10. ERROR HANDLING
# =============================================================================

print("\n" + "=" * 60)
print("10. ERROR HANDLING")
print("=" * 60)

# Try-except to handle errors
def safe_divide(a, b):
    """Safely divide two numbers"""
    try:
        result = a / b
        return f"{a} / {b} = {result}"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError:
        return "Error: Invalid input types!"

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("10", 2))

# =============================================================================
# 11. WORKING WITH FILES
# =============================================================================

print("\n" + "=" * 60)
print("11. WORKING WITH FILES")
print("=" * 60)

# Write to a file
filename = "demo_output.txt"

with open(filename, "w") as file:
    file.write("Hello from Python!\n")
    file.write("This is a demo file.\n")
    file.write("Files are easy to work with.\n")

print(f"Created file: {filename}")

# Read from a file
with open(filename, "r") as file:
    content = file.read()
    print(f"File contents:\n{content}")

# Read line by line
print("Reading line by line:")
with open(filename, "r") as file:
    for line_number, line in enumerate(file, 1):
        print(f"  Line {line_number}: {line.strip()}")

# =============================================================================
# 12. CLASSES AND OBJECTS (Object-Oriented Programming)
# =============================================================================

print("\n" + "=" * 60)
print("12. CLASSES AND OBJECTS")
print("=" * 60)

# Define a class
class Dog:
    """A simple Dog class"""

    def __init__(self, name, breed, age):
        """Constructor - initialize the dog"""
        self.name = name
        self.breed = breed
        self.age = age

    def bark(self):
        """Make the dog bark"""
        return f"{self.name} says: Woof! Woof!"

    def get_info(self):
        """Get dog information"""
        return f"{self.name} is a {self.age}-year-old {self.breed}"

# Create objects (instances)
dog1 = Dog("Buddy", "Golden Retriever", 3)
dog2 = Dog("Max", "German Shepherd", 5)

print(dog1.get_info())
print(dog1.bark())
print(dog2.get_info())
print(dog2.bark())

# =============================================================================
# 13. IMPORTING MODULES
# =============================================================================

print("\n" + "=" * 60)
print("13. IMPORTING MODULES")
print("=" * 60)

# Import built-in modules
import random
import datetime
import math

# Random number
random_number = random.randint(1, 100)
print(f"Random number (1-100): {random_number}")

# Current date and time
now = datetime.datetime.now()
print(f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# Math operations
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Value of pi: {math.pi}")

# =============================================================================
# 14. PRACTICAL EXAMPLE: Calculator
# =============================================================================

print("\n" + "=" * 60)
print("14. PRACTICAL EXAMPLE: SIMPLE CALCULATOR")
print("=" * 60)

class Calculator:
    """A simple calculator class"""

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            return "Error: Division by zero"
        return a / b

# Use the calculator
calc = Calculator()
print(f"10 + 5 = {calc.add(10, 5)}")
print(f"10 - 5 = {calc.subtract(10, 5)}")
print(f"10 * 5 = {calc.multiply(10, 5)}")
print(f"10 / 5 = {calc.divide(10, 5)}")
print(f"10 / 0 = {calc.divide(10, 0)}")

# =============================================================================
# END OF DEMO
# =============================================================================

print("\n" + "=" * 60)
print("DEMO COMPLETE!")
print("=" * 60)
print("\nYou've learned:")
print("  1. Variables and data types")
print("  2. Basic operations")
print("  3. Lists")
print("  4. Dictionaries")
print("  5. Conditionals")
print("  6. Loops")
print("  7. Functions")
print("  8. List comprehensions")
print("  9. String formatting")
print(" 10. Error handling")
print(" 11. File operations")
print(" 12. Classes and objects")
print(" 13. Importing modules")
print(" 14. Practical examples")
print("\nNext step: Learn Flask web development!")
print("=" * 60)
