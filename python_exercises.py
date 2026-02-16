"""
Python Programming Exercises
=============================

Complete these exercises to practice Python basics.
Solutions are provided at the bottom.

Instructions:
1. Try to solve each exercise yourself first
2. Test your solution
3. Check the solution if you get stuck
"""

# =============================================================================
# EXERCISE 1: Variables and Data Types
# =============================================================================

print("EXERCISE 1: Variables and Data Types")
print("-" * 50)

"""
Task: Create variables for:
- Your name (string)
- Your age (integer)
- Your height in meters (float)
- Whether you like Python (boolean)

Then print them in a formatted string.
"""

# Your code here:


# Expected output: "My name is [name], I am [age] years old, [height]m tall, and I like Python: [True/False]"

# =============================================================================
# EXERCISE 2: Basic Operations
# =============================================================================

print("\n\nEXERCISE 2: Basic Operations")
print("-" * 50)

"""
Task: Write a program that:
1. Takes two numbers (you can hardcode them)
2. Calculates and prints:
   - Sum
   - Difference
   - Product
   - Quotient
   - Remainder
"""

# Your code here:
num1 = 15
num2 = 4

# Print the results


# =============================================================================
# EXERCISE 3: Lists
# =============================================================================

print("\n\nEXERCISE 3: Lists")
print("-" * 50)

"""
Task: Given a list of numbers, write code to:
1. Add the number 6 to the list
2. Remove the number 3
3. Print the length of the list
4. Print the largest and smallest numbers
5. Print the sum of all numbers
"""

# Your code here:
numbers = [1, 2, 3, 4, 5]

# Your solution here:


# =============================================================================
# EXERCISE 4: Dictionaries
# =============================================================================

print("\n\nEXERCISE 4: Dictionaries")
print("-" * 50)

"""
Task: Create a dictionary representing a book with:
- title
- author
- year
- pages

Then:
1. Print the book's title
2. Add a new key "genre"
3. Update the year
4. Print all keys and values
"""

# Your code here:


# =============================================================================
# EXERCISE 5: Conditionals
# =============================================================================

print("\n\nEXERCISE 5: Conditionals")
print("-" * 50)

"""
Task: Write a program that:
1. Takes a temperature in Celsius (you can hardcode it)
2. Prints a message based on the temperature:
   - Below 0: "Freezing"
   - 0-15: "Cold"
   - 16-25: "Comfortable"
   - Above 25: "Hot"
"""

# Your code here:
temperature = 22

# Your solution here:


# =============================================================================
# EXERCISE 6: For Loops
# =============================================================================

print("\n\nEXERCISE 6: For Loops")
print("-" * 50)

"""
Task: Write a program that:
1. Prints numbers from 1 to 10
2. Prints only even numbers from 1 to 20
3. Prints the multiplication table for 5 (5x1 to 5x10)
"""

# Your code here:

# 1. Numbers 1 to 10


# 2. Even numbers 1 to 20


# 3. Multiplication table for 5


# =============================================================================
# EXERCISE 7: While Loops
# =============================================================================

print("\n\nEXERCISE 7: While Loops")
print("-" * 50)

"""
Task: Write a program that:
1. Counts down from 10 to 1
2. Prints "Blast off!" at the end
"""

# Your code here:


# =============================================================================
# EXERCISE 8: Functions
# =============================================================================

print("\n\nEXERCISE 8: Functions")
print("-" * 50)

"""
Task: Create the following functions:

1. is_even(number) - returns True if number is even, False otherwise
2. celsius_to_fahrenheit(celsius) - converts Celsius to Fahrenheit
   Formula: F = (C × 9/5) + 32
3. find_max(a, b, c) - returns the largest of three numbers
"""

# Your code here:

def is_even(number):
    # Your code here
    pass

def celsius_to_fahrenheit(celsius):
    # Your code here
    pass

def find_max(a, b, c):
    # Your code here
    pass

# Test your functions:
# print(is_even(4))  # Should print True
# print(celsius_to_fahrenheit(0))  # Should print 32.0
# print(find_max(10, 25, 15))  # Should print 25


# =============================================================================
# EXERCISE 9: List Comprehensions
# =============================================================================

print("\n\nEXERCISE 9: List Comprehensions")
print("-" * 50)

"""
Task: Use list comprehensions to:
1. Create a list of squares from 1 to 10
2. Create a list of even numbers from 1 to 20
3. Create a list of words with more than 3 letters from:
   ["cat", "elephant", "dog", "lion", "ant", "tiger"]
"""

# Your code here:

# 1. Squares


# 2. Even numbers


# 3. Long words
words = ["cat", "elephant", "dog", "lion", "ant", "tiger"]


# =============================================================================
# EXERCISE 10: File Operations
# =============================================================================

print("\n\nEXERCISE 10: File Operations")
print("-" * 50)

"""
Task:
1. Create a file "students.txt" with 3 student names (one per line)
2. Read the file and print each name
3. Count how many students are in the file
"""

# Your code here:

# 1. Write to file


# 2. Read and print


# 3. Count students


# =============================================================================
# EXERCISE 11: Classes
# =============================================================================

print("\n\nEXERCISE 11: Classes")
print("-" * 50)

"""
Task: Create a Rectangle class with:
- Constructor that takes width and height
- Method area() that returns the area
- Method perimeter() that returns the perimeter
- Method is_square() that returns True if it's a square

Then create a rectangle object and test all methods.
"""

# Your code here:

class Rectangle:
    def __init__(self, width, height):
        # Your code here
        pass

    def area(self):
        # Your code here
        pass

    def perimeter(self):
        # Your code here
        pass

    def is_square(self):
        # Your code here
        pass

# Test your class:
# rect = Rectangle(5, 10)
# print(rect.area())  # Should print 50
# print(rect.perimeter())  # Should print 30
# print(rect.is_square())  # Should print False


# =============================================================================
# EXERCISE 12: Challenge - FizzBuzz
# =============================================================================

print("\n\nEXERCISE 12: Challenge - FizzBuzz")
print("-" * 50)

"""
Task: Write a program that prints numbers from 1 to 30, but:
- For multiples of 3, print "Fizz" instead of the number
- For multiples of 5, print "Buzz" instead of the number
- For multiples of both 3 and 5, print "FizzBuzz"
- Otherwise, print the number

Example output: 1, 2, Fizz, 4, Buzz, Fizz, 7, 8, Fizz, Buzz, 11, Fizz, 13, 14, FizzBuzz, ...
"""

# Your code here:


# =============================================================================
# EXERCISE 13: Challenge - Palindrome Checker
# =============================================================================

print("\n\nEXERCISE 13: Challenge - Palindrome Checker")
print("-" * 50)

"""
Task: Write a function that checks if a word is a palindrome
(reads the same forwards and backwards, e.g., "radar", "level")

def is_palindrome(word):
    # Your code here

Test with: "radar", "python", "racecar", "hello"
"""

# Your code here:


# =============================================================================
# EXERCISE 14: Challenge - Word Counter
# =============================================================================

print("\n\nEXERCISE 14: Challenge - Word Counter")
print("-" * 50)

"""
Task: Write a function that counts how many times each word appears in a sentence.
Return a dictionary with words as keys and counts as values.

Example:
sentence = "the cat and the dog and the mouse"
Result: {"the": 3, "cat": 1, "and": 2, "dog": 1, "mouse": 1}
"""

# Your code here:


# =============================================================================
# EXERCISE 15: Challenge - Grade Calculator
# =============================================================================

print("\n\nEXERCISE 15: Challenge - Grade Calculator")
print("-" * 50)

"""
Task: Create a Student class that:
- Stores a student's name and a list of grades
- Has a method add_grade(grade) to add a grade
- Has a method average() that returns the average grade
- Has a method letter_grade() that returns:
  - "A" for average >= 90
  - "B" for average >= 80
  - "C" for average >= 70
  - "D" for average >= 60
  - "F" for average < 60
"""

# Your code here:


###############################################################################
###############################################################################
###############################################################################
#
#                              SOLUTIONS BELOW
#                           (Try first before looking!)
#
###############################################################################
###############################################################################
###############################################################################

print("\n\n" + "=" * 70)
print("SOLUTIONS")
print("=" * 70)

# SOLUTION 1
print("\n--- Solution 1 ---")
name = "Alice"
age = 25
height = 1.75
likes_python = True
print(f"My name is {name}, I am {age} years old, {height}m tall, and I like Python: {likes_python}")

# SOLUTION 2
print("\n--- Solution 2 ---")
num1 = 15
num2 = 4
print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
print(f"Quotient: {num1 / num2}")
print(f"Remainder: {num1 % num2}")

# SOLUTION 3
print("\n--- Solution 3 ---")
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
numbers.remove(3)
print(f"Length: {len(numbers)}")
print(f"Largest: {max(numbers)}")
print(f"Smallest: {min(numbers)}")
print(f"Sum: {sum(numbers)}")

# SOLUTION 4
print("\n--- Solution 4 ---")
book = {
    "title": "1984",
    "author": "George Orwell",
    "year": 1949,
    "pages": 328
}
print(f"Title: {book['title']}")
book["genre"] = "Dystopian"
book["year"] = 2024
for key, value in book.items():
    print(f"{key}: {value}")

# SOLUTION 5
print("\n--- Solution 5 ---")
temperature = 22
if temperature < 0:
    print("Freezing")
elif temperature <= 15:
    print("Cold")
elif temperature <= 25:
    print("Comfortable")
else:
    print("Hot")

# SOLUTION 6
print("\n--- Solution 6 ---")
# 1
for i in range(1, 11):
    print(i, end=" ")
print()

# 2
for i in range(1, 21):
    if i % 2 == 0:
        print(i, end=" ")
print()

# 3
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

# SOLUTION 7
print("\n--- Solution 7 ---")
count = 10
while count > 0:
    print(count, end=" ")
    count -= 1
print("Blast off!")

# SOLUTION 8
print("\n--- Solution 8 ---")
def is_even(number):
    return number % 2 == 0

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def find_max(a, b, c):
    return max(a, b, c)

print(is_even(4))
print(celsius_to_fahrenheit(0))
print(find_max(10, 25, 15))

# SOLUTION 9
print("\n--- Solution 9 ---")
squares = [x**2 for x in range(1, 11)]
print(squares)

evens = [x for x in range(1, 21) if x % 2 == 0]
print(evens)

words = ["cat", "elephant", "dog", "lion", "ant", "tiger"]
long_words = [word for word in words if len(word) > 3]
print(long_words)

# SOLUTION 10
print("\n--- Solution 10 ---")
# Write
with open("students.txt", "w") as f:
    f.write("Alice\n")
    f.write("Bob\n")
    f.write("Charlie\n")

# Read
with open("students.txt", "r") as f:
    students = f.readlines()
    for student in students:
        print(student.strip())

# Count
print(f"Total students: {len(students)}")

# SOLUTION 11
print("\n--- Solution 11 ---")
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

rect = Rectangle(5, 10)
print(f"Area: {rect.area()}")
print(f"Perimeter: {rect.perimeter()}")
print(f"Is square: {rect.is_square()}")

# SOLUTION 12
print("\n--- Solution 12 ---")
for i in range(1, 31):
    if i % 15 == 0:
        print("FizzBuzz", end=" ")
    elif i % 3 == 0:
        print("Fizz", end=" ")
    elif i % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(i, end=" ")
print()

# SOLUTION 13
print("\n--- Solution 13 ---")
def is_palindrome(word):
    return word == word[::-1]

print(is_palindrome("radar"))
print(is_palindrome("python"))
print(is_palindrome("racecar"))
print(is_palindrome("hello"))

# SOLUTION 14
print("\n--- Solution 14 ---")
def count_words(sentence):
    words = sentence.lower().split()
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    return word_count

sentence = "the cat and the dog and the mouse"
print(count_words(sentence))

# SOLUTION 15
print("\n--- Solution 15 ---")
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def letter_grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

student = Student("Alice")
student.add_grade(85)
student.add_grade(92)
student.add_grade(88)
print(f"{student.name}'s average: {student.average():.2f}")
print(f"Letter grade: {student.letter_grade()}")

print("\n" + "=" * 70)
print("All exercises completed!")
print("=" * 70)
