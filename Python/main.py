"""
PYTHON LEARNING NOTES
365 Days of Learning | Python

How to use this file:
1. Run: python main.py
2. Choose a topic from the menu.
3. Read the examples and practise by changing the values.

Each topic is inside its own function, so examples do not all run at once.
"""


# ============================================================
# 1. VARIABLES AND DATA TYPES
# ============================================================
def variables_and_data_types():
    print("\n--- Variables and Data Types ---")

    name = "Rudhra"
    age = 21
    height = 5.5
    complex_number = 3 + 4j
    is_learning = True

    print("Name:", name)
    print("Age:", age)
    print("Height:", height)
    print("Complex number:", complex_number)
    print("Is learning:", is_learning)

    print("\nData types:")
    print(type(name))
    print(type(age))
    print(type(height))
    print(type(complex_number))
    print(type(is_learning))

    # Naming styles
    pascal_case = "Example"
    camelCase = "Example"
    snake_case = "Example"
    print(pascal_case, camelCase, snake_case)


# ============================================================
# 2. OPERATORS
# ============================================================
def operators():
    print("\n--- Operators ---")

    a = 5
    b = 32

    print("Addition:", a + b)
    print("Subtraction:", b - a)
    print("Multiplication:", a * b)
    print("Division:", b / a)
    print("Floor division:", b // a)
    print("Modulus:", b % a)
    print("Exponent:", a ** 3)

    # Assignment operators
    total = 20
    total += 10
    total *= 2
    print("Updated total:", total)

    # Comparison and logical operators
    print("a == b:", a == b)
    print("a != b:", a != b)
    print("a < b:", a < b)
    print("Logical AND:", a < b and b > 10)
    print("Logical OR:", a > b or b > 10)
    print("Logical NOT:", not (a == b))

    # Operator precedence: division happens before addition
    print("12 + 4 / 2 =", 12 + 4 / 2)


# ============================================================
# 3. STRINGS
# ============================================================
def strings():
    print("\n--- Strings ---")

    text = "PYTHON PROGRAMMING"
    name = "Rudhra"
    age = 21

    print("Complete string:", text)
    print("First character:", text[0])
    print("Last character:", text[-1])
    print("String slice:", text[0:6])
    print("Reverse:", text[::-1])
    print(f"My name is {name} and my age is {age}.")

    sample = "Python123"
    print("Uppercase:", sample.upper())
    print("Lowercase:", sample.lower())
    print("Is alphabetic:", sample.isalpha())
    print("Is numeric:", sample.isdigit())
    print("Length:", len(sample))

    # Count alphabets, digits and special characters
    value = "Python123@#"
    alphabets = digits = special_characters = 0

    for character in value:
        if character.isalpha():
            alphabets += 1
        elif character.isdigit():
            digits += 1
        else:
            special_characters += 1

    print("Alphabets:", alphabets)
    print("Digits:", digits)
    print("Special characters:", special_characters)


# ============================================================
# 4. CONDITIONAL STATEMENTS
# ============================================================
def conditions():
    print("\n--- If, Elif and Else ---")

    number = 12

    if number > 0:
        print("Positive number")
    elif number < 0:
        print("Negative number")
    else:
        print("Zero")

    # Even or odd
    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

    # Find the greatest of two numbers
    first = 25
    second = 40

    if first > second:
        print(first, "is greater")
    elif second > first:
        print(second, "is greater")
    else:
        print("Both numbers are equal")

    # Voting eligibility
    user_age = 21
    if user_age >= 18:
        print("Eligible to vote")
    else:
        print("Not eligible to vote")

    # Leap year
    year = 2024
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(year, "is a leap year")
    else:
        print(year, "is not a leap year")


# ============================================================
# 5. LOOPS
# ============================================================
def loops():
    print("\n--- For and While Loops ---")

    # Print numbers from 1 to 5
    for number in range(1, 6):
        print(number)

    # Multiplication table
    table_number = 5
    print(f"\nTable of {table_number}:")
    for i in range(1, 11):
        print(f"{table_number} x {i} = {table_number * i}")

    # Sum of numbers from 1 to n
    n = 5
    total = 0
    for i in range(1, n + 1):
        total += i
    print("Sum from 1 to", n, "is", total)

    # Factorial
    factorial_number = 5
    factorial = 1
    for i in range(1, factorial_number + 1):
        factorial *= i
    print("Factorial:", factorial)

    # While loop
    count = 1
    while count <= 5:
        print("While count:", count)
        count += 1

    # Break and continue
    for i in range(1, 6):
        if i == 3:
            continue
        if i == 5:
            break
        print("Loop value:", i)


# ============================================================
# 6. NUMBER PRACTICE
# ============================================================
def number_practice():
    print("\n--- Number Practice ---")

    # Prime number check
    number = 17
    if number < 2:
        is_prime = False
    else:
        is_prime = True
        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                is_prime = False
                break

    print(number, "is prime" if is_prime else "is not prime")

    # Factors of a number
    number = 12
    factors = []
    for i in range(1, number + 1):
        if number % i == 0:
            factors.append(i)
    print("Factors:", factors)

    # Perfect number check
    number = 28
    divisor_sum = 0
    for i in range(1, number):
        if number % i == 0:
            divisor_sum += i
    print(number, "is a perfect number" if divisor_sum == number else "is not a perfect number")

    # Reverse a number
    original = 1234
    temporary = original
    reverse = 0
    while temporary > 0:
        digit = temporary % 10
        reverse = reverse * 10 + digit
        temporary //= 10
    print("Reverse of", original, "is", reverse)

    # Palindrome number
    palindrome_number = 121
    temporary = palindrome_number
    reverse = 0
    while temporary > 0:
        reverse = reverse * 10 + temporary % 10
        temporary //= 10
    print("Palindrome number:", reverse == palindrome_number)


# ============================================================
# 7. LISTS, TUPLES AND SETS
# ============================================================
def collections():
    print("\n--- Lists, Tuples and Sets ---")

    # List: ordered and mutable
    numbers = [12, 435, 67, 89, 23]
    numbers.append(100)
    print("List:", numbers)
    print("First item:", numbers[0])
    print("List length:", len(numbers))

    total = 0
    for number in numbers:
        total += number
    print("Average:", total / len(numbers))
    print("Largest:", max(numbers))
    print("Smallest:", min(numbers))

    # Tuple: ordered and immutable
    coordinates = (10, 20, 30)
    print("Tuple:", coordinates)
    print("Count of 20:", coordinates.count(20))

    # A single-item tuple needs a comma
    single_item_tuple = (1,)
    print("Single item tuple type:", type(single_item_tuple))

    # Set: stores unique values
    first_set = {1, 2, 3, 3, 4}
    second_set = {3, 4, 5, 6}
    print("Set:", first_set)
    print("Union:", first_set | second_set)
    print("Intersection:", first_set & second_set)
    print("Difference:", first_set - second_set)


# ============================================================
# 8. DICTIONARIES
# ============================================================
def dictionaries():
    print("\n--- Dictionaries ---")

    student = {
        "name": "Rudhra",
        "age": 21,
        "course": "Python"
    }

    print("Student:", student)
    print("Name:", student["name"])

    # Add and update values
    student["city"] = "India"
    student["age"] = 22
    print("Updated student:", student)

    # Loop through key-value pairs
    for key, value in student.items():
        print(f"{key}: {value}")

    # Count the frequency of each item
    values = [1, 1, 2, 2, 2, 3, 3, 4]
    frequency = {}
    for value in values:
        frequency[value] = frequency.get(value, 0) + 1
    print("Frequency:", frequency)


# ============================================================
# 9. FUNCTIONS
# ============================================================
def functions():
    print("\n--- Functions ---")

    def greet(name):
        print(f"Hello, {name}!")

    def add(first, second):
        return first + second

    def is_palindrome(value):
        cleaned_value = value.lower().replace(" ", "")
        return cleaned_value == cleaned_value[::-1]

    greet("Rudhra")
    print("Addition:", add(12, 67))
    print("Is 'NAMAN' a palindrome?", is_palindrome("NAMAN"))

    # Keyword arguments
    def introduce(name, age):
        print(f"My name is {name} and I am {age} years old.")

    introduce(age=21, name="Rudhra")

    # *args accepts multiple positional arguments
    def add_all(*numbers):
        return sum(numbers)

    print("Sum using *args:", add_all(10, 20, 30))

    # **kwargs accepts multiple keyword arguments
    def show_information(**details):
        for key, value in details.items():
            print(f"{key}: {value}")

    show_information(name="Rudhra", skill="Python", level="Beginner")


# ============================================================
# 10. EXCEPTION HANDLING
# ============================================================
def exception_handling():
    print("\n--- Exception Handling ---")

    try:
        number = int(input("Enter a number: "))
        result = 10 / number
    except ValueError:
        print("Please enter a valid integer.")
    except ZeroDivisionError:
        print("You cannot divide by zero.")
    else:
        print("Result:", result)
    finally:
        print("The operation has finished.")

    # Raising an exception
    age = 15
    try:
        if age < 18:
            raise ValueError("Age must be 18 or above.")
        print("Access allowed")
    except ValueError as error:
        print("Error:", error)


# ============================================================
# 11. FILE HANDLING
# ============================================================
def file_handling():
    print("\n--- File Handling ---")

    file_name = "practice.txt"

    # 'w' creates or replaces a file; 'a' appends to it.
    with open(file_name, "w", encoding="utf-8") as file:
        file.write("I am learning Python file handling.\n")

    with open(file_name, "a", encoding="utf-8") as file:
        file.write("This line was appended.\n")

    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()

    print(content)


# ============================================================
# 12. OBJECT-ORIENTED PROGRAMMING (OOP)
# ============================================================
def oops():
    print("\n--- Object-Oriented Programming ---")

    class Animal:
        species = "Animal"  # Class attribute

        def __init__(self, name, age):
            self.name = name  # Instance attribute
            self.age = age

        def show(self):
            print(f"Name: {self.name}, Age: {self.age}")

        def __str__(self):
            return f"{self.name} is {self.age} years old."

    class Human(Animal):
        def __init__(self, name, age, city):
            super().__init__(name, age)
            self.city = city

        def show(self):
            print(f"Name: {self.name}, Age: {self.age}, City: {self.city}")

    animal = Animal("Lion", 5)
    person = Human("Rudhra", 21, "Pune")

    animal.show()
    person.show()
    print(person)
    print("Class attribute:", Animal.species)


# ============================================================
# 13. COMPREHENSIONS, MAP AND DECORATORS
# ============================================================
def advanced_python_basics():
    print("\n--- Comprehensions, Map and Decorators ---")

    # List comprehension
    squares = [number ** 2 for number in range(1, 6)]
    print("Squares:", squares)

    # Dictionary comprehension
    square_dictionary = {number: number ** 2 for number in range(1, 6)}
    print("Square dictionary:", square_dictionary)

    # map()
    numbers = [1, 2, 3, 4]
    doubled = list(map(lambda number: number * 2, numbers))
    print("Doubled numbers:", doubled)

    # Decorator
    def decorator(function):
        def wrapper(*args, **kwargs):
            print("Function is starting...")
            result = function(*args, **kwargs)
            print("Function has finished.")
            return result
        return wrapper

    @decorator
    def addition(first, second):
        answer = first + second
        print("Total:", answer)
        return answer

    addition(12, 67)


# ============================================================
# 14. PATTERN PROGRAMS
# ============================================================
def patterns():
    print("\n--- Pattern Programs ---")

    rows = 5
    print("Right triangle:")
    for i in range(1, rows + 1):
        print("* " * i)

    print("\nInverted triangle:")
    for i in range(rows, 0, -1):
        print("* " * i)


# ============================================================
# MAIN MENU
# ============================================================
def main():
    topics = {
        "1": ("Variables and data types", variables_and_data_types),
        "2": ("Operators", operators),
        "3": ("Strings", strings),
        "4": ("Conditional statements", conditions),
        "5": ("Loops", loops),
        "6": ("Number practice", number_practice),
        "7": ("Lists, tuples and sets", collections),
        "8": ("Dictionaries", dictionaries),
        "9": ("Functions", functions),
        "10": ("Exception handling", exception_handling),
        "11": ("File handling", file_handling),
        "12": ("OOP", oops),
        "13": ("Comprehensions, map and decorators", advanced_python_basics),
        "14": ("Pattern programs", patterns),
    }

    while True:
        print("\n========== PYTHON LEARNING MENU ==========")
        for key, (topic_name, _) in topics.items():
            print(f"{key}. {topic_name}")
        print("0. Exit")

        choice = input("\nChoose a topic: ").strip()

        if choice == "0":
            print("Keep learning. See you next time!")
            break
        elif choice in topics:
            topics[choice][1]()
        else:
            print("Invalid choice. Please select a number from the menu.")


if __name__ == "__main__":
    main()
