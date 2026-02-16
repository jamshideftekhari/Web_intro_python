# Python Programming Basics

A beginner-friendly introduction to Python programming concepts.

---

## Table of Contents

1. [Introduction](#introduction)
2. [Running Python Code](#running-python-code)
3. [Variables and Data Types](#variables-and-data-types)
4. [Operators](#operators)
5. [Data Structures](#data-structures)
6. [Control Flow](#control-flow)
7. [Functions](#functions)
8. [File Operations](#file-operations)
9. [Object-Oriented Programming](#object-oriented-programming)
10. [Modules and Packages](#modules-and-packages)
11. [Best Practices](#best-practices)
12. [Practice Exercises](#practice-exercises)

---

## Introduction

Python is a versatile, high-level programming language that emphasizes code readability. It's used for:
- Web development (Django, Flask)
- Data science and machine learning
- Automation and scripting
- Game development
- Desktop applications

### Why Python?

- **Easy to learn:** Clear syntax that reads like English
- **Powerful:** Capable of handling complex tasks
- **Versatile:** Used across many domains
- **Large ecosystem:** Thousands of libraries available

---

## Running Python Code

### Method 1: Interactive Python Shell

```bash
# Open Python shell
python

# Try it
>>> print("Hello, World!")
Hello, World!
>>> 2 + 2
4
>>> exit()
```

### Method 2: Python Script File

1. Create a file `hello.py`:
```python
print("Hello, World!")
```

2. Run it:
```bash
python hello.py
```

### Method 3: IDLE (Python's built-in IDE)

- Comes with Python installation
- Good for beginners
- Has interactive shell and script editor

---

## Variables and Data Types

### Variables

Variables store data. No need to declare types explicitly.

```python
# Variable assignment
name = "Alice"
age = 25
height = 5.6
is_student = True

# Multiple assignment
x, y, z = 1, 2, 3

# Same value to multiple variables
a = b = c = 0
```

### Data Types

#### 1. Numbers

```python
# Integer
age = 25
count = -10

# Float
price = 19.99
temperature = -5.5

# Complex (rarely used)
complex_num = 3 + 4j
```

#### 2. Strings

```python
# String creation
name = "Alice"
message = 'Hello'
multiline = """This is a
multiline string"""

# String operations
greeting = "Hello" + " " + "World"  # Concatenation
repeated = "Hi! " * 3                # Repetition
length = len("Python")               # Length: 6

# String methods
text = "  Python Programming  "
print(text.strip())      # Remove whitespace
print(text.lower())      # Convert to lowercase
print(text.upper())      # Convert to uppercase
print(text.replace("Python", "Java"))
print(text.split())      # Split into list
```

#### 3. Booleans

```python
is_active = True
is_logged_in = False

# Boolean operations
print(True and False)   # False
print(True or False)    # True
print(not True)         # False
```

#### 4. None Type

```python
result = None  # Represents absence of value
```

### Type Conversion

```python
# Convert between types
age = int("25")          # String to int
price = float("19.99")   # String to float
text = str(123)          # Number to string

# Check type
print(type(age))         # <class 'int'>
```

---

## Operators

### Arithmetic Operators

```python
x = 10
y = 3

print(x + y)    # Addition: 13
print(x - y)    # Subtraction: 7
print(x * y)    # Multiplication: 30
print(x / y)    # Division: 3.333...
print(x // y)   # Integer division: 3
print(x % y)    # Modulus (remainder): 1
print(x ** y)   # Exponentiation: 1000
```

### Comparison Operators

```python
print(5 == 5)   # Equal: True
print(5 != 3)   # Not equal: True
print(5 > 3)    # Greater than: True
print(5 < 3)    # Less than: False
print(5 >= 5)   # Greater or equal: True
print(5 <= 3)   # Less or equal: False
```

### Logical Operators

```python
print(True and False)   # False
print(True or False)    # True
print(not True)         # False
```

### Assignment Operators

```python
x = 5       # Assignment
x += 3      # Same as: x = x + 3
x -= 2      # Same as: x = x - 2
x *= 4      # Same as: x = x * 4
x /= 2      # Same as: x = x / 2
```

---

## Data Structures

### Lists

Ordered, mutable collections.

```python
# Create list
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]

# Access elements
print(fruits[0])      # First: "apple"
print(fruits[-1])     # Last: "orange"
print(fruits[1:3])    # Slice: ["banana", "orange"]

# Modify list
fruits.append("grape")          # Add to end
fruits.insert(1, "mango")       # Insert at position
fruits.remove("banana")         # Remove by value
popped = fruits.pop()           # Remove and return last
fruits[0] = "pear"             # Change element

# List operations
length = len(fruits)            # Number of items
sorted_fruits = sorted(fruits)  # Sort (returns new list)
fruits.reverse()               # Reverse in place

# List comprehension
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
```

### Tuples

Ordered, immutable collections.

```python
# Create tuple
coordinates = (10, 20)
person = ("Alice", 25, "Engineer")

# Access elements
x = coordinates[0]
y = coordinates[1]

# Unpack tuple
name, age, job = person

# Tuples are immutable (cannot be changed)
# coordinates[0] = 15  # This would cause an error
```

### Dictionaries

Key-value pairs, unordered (before Python 3.7).

```python
# Create dictionary
student = {
    "name": "Alice",
    "age": 20,
    "major": "CS"
}

# Access values
print(student["name"])           # "Alice"
print(student.get("age"))        # 20
print(student.get("gpa", 0.0))   # Default if not found

# Modify dictionary
student["age"] = 21              # Update
student["gpa"] = 3.8             # Add new key
del student["major"]             # Delete key

# Dictionary methods
keys = student.keys()            # Get all keys
values = student.values()        # Get all values
items = student.items()          # Get key-value pairs

# Iterate through dictionary
for key, value in student.items():
    print(f"{key}: {value}")
```

### Sets

Unordered collections of unique elements.

```python
# Create set
numbers = {1, 2, 3, 4, 5}
fruits = {"apple", "banana", "orange"}

# Add and remove
numbers.add(6)
numbers.remove(3)

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}

union = set1 | set2              # {1, 2, 3, 4, 5}
intersection = set1 & set2       # {3}
difference = set1 - set2         # {1, 2}
```

---

## Control Flow

### If Statements

```python
age = 18

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")

# Ternary operator
status = "Adult" if age >= 18 else "Minor"
```

### For Loops

```python
# Loop over list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# Loop with range
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print(i)

# Loop with enumerate (get index and value)
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Loop through dictionary
student = {"name": "Alice", "age": 20}
for key, value in student.items():
    print(f"{key}: {value}")
```

### While Loops

```python
count = 0
while count < 5:
    print(count)
    count += 1

# Break and continue
for i in range(10):
    if i == 3:
        continue  # Skip this iteration
    if i == 7:
        break     # Exit loop
    print(i)
```

---

## Functions

Functions are reusable blocks of code.

### Basic Functions

```python
# Define function
def greet(name):
    """Greet someone by name"""
    return f"Hello, {name}!"

# Call function
message = greet("Alice")
print(message)
```

### Parameters and Arguments

```python
# Multiple parameters
def add(a, b):
    return a + b

result = add(5, 3)

# Default parameters
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Alice"))              # Hello, Alice!
print(greet("Bob", "Hi"))          # Hi, Bob!

# Keyword arguments
def describe_pet(animal, name):
    print(f"I have a {animal} named {name}")

describe_pet(animal="dog", name="Buddy")
describe_pet(name="Whiskers", animal="cat")

# Variable number of arguments
def sum_all(*numbers):
    return sum(numbers)

print(sum_all(1, 2, 3, 4, 5))  # 15

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")
```

### Lambda Functions

Anonymous, small functions.

```python
# Regular function
def square(x):
    return x ** 2

# Lambda equivalent
square = lambda x: x ** 2

print(square(5))  # 25

# Common use: with map, filter, sorted
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

---

## File Operations

### Reading Files

```python
# Read entire file
with open("file.txt", "r") as file:
    content = file.read()
    print(content)

# Read line by line
with open("file.txt", "r") as file:
    for line in file:
        print(line.strip())

# Read into list
with open("file.txt", "r") as file:
    lines = file.readlines()
```

### Writing Files

```python
# Write (overwrites existing file)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Python is awesome!\n")

# Append
with open("output.txt", "a") as file:
    file.write("New line\n")
```

### File Modes

- `"r"` - Read (default)
- `"w"` - Write (overwrites)
- `"a"` - Append
- `"r+"` - Read and write
- `"b"` - Binary mode (e.g., `"rb"`, `"wb"`)

---

## Object-Oriented Programming

### Classes and Objects

```python
# Define a class
class Person:
    """A simple Person class"""

    def __init__(self, name, age):
        """Constructor"""
        self.name = name
        self.age = age

    def introduce(self):
        """Method"""
        return f"Hi, I'm {self.name} and I'm {self.age} years old"

    def birthday(self):
        """Method that modifies state"""
        self.age += 1

# Create objects
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

print(person1.introduce())
person1.birthday()
print(f"{person1.name} is now {person1.age}")
```

### Inheritance

```python
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        pass

# Child classes
class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

# Use
dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.speak())
print(cat.speak())
```

---

## Modules and Packages

### Importing Modules

```python
# Import entire module
import math
print(math.sqrt(16))

# Import specific functions
from math import sqrt, pi
print(sqrt(16))
print(pi)

# Import with alias
import random as rnd
print(rnd.randint(1, 10))

# Import everything (not recommended)
from math import *
```

### Useful Built-in Modules

```python
# Random
import random
print(random.randint(1, 100))
print(random.choice(['a', 'b', 'c']))

# Datetime
import datetime
now = datetime.datetime.now()
print(now)

# OS
import os
print(os.getcwd())  # Current directory
```

---

## Best Practices

### Code Style (PEP 8)

```python
# Good variable names
student_name = "Alice"
total_count = 10

# Bad variable names
n = "Alice"
x = 10

# Function names: lowercase with underscores
def calculate_total_price():
    pass

# Class names: PascalCase
class StudentRecord:
    pass

# Constants: UPPERCASE
MAX_SIZE = 100
API_KEY = "abc123"
```

### Comments and Documentation

```python
# Single-line comment

"""
Multi-line comment
or docstring
"""

def greet(name):
    """
    Greet a person by name.

    Args:
        name (str): The name of the person

    Returns:
        str: A greeting message
    """
    return f"Hello, {name}!"
```

---

## Practice Exercises

See [python_exercises.py](python_exercises.py) for hands-on practice!

---

## Next Steps

1. Complete the practice exercises
2. Run [python_demo.py](python_demo.py)
3. Move on to Flask web development
4. Build real projects!

---

## Additional Resources

- **Official Python Tutorial:** https://docs.python.org/3/tutorial/
- **Python for Beginners:** https://www.python.org/about/gettingstarted/
- **Real Python:** https://realpython.com/
- **LeetCode (Practice):** https://leetcode.com/

---

**Happy coding!** 🐍
