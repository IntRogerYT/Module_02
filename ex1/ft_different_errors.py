"""
========== EXERCISE 1: DIFFERENT TYPES OF PROBLEMS ==========

--- DESCRIPTION ---
Your garden program might encounter different types of problems.
Python has different types of errors for different situations, and you can catch them separately or together.

--- REQUISITES ---
Write a function **garden_operations()** that demonstrates these common errors:
 • ValueError - when someone gives bad data (like "abc" instead of a number)
 • ZeroDivisionError - when you try to divide by zero
 • FileNotFoundError - when you try to open a file that doesn't exist
 • KeyError - when you look for something that isn't in a dictionary

Create a **test_error_types()** function that:
 • Shows each type of error happening
 • Catches each error and explains what went wrong
 • Demonstrates that your program continues running after each error
 • Shows how to catch multiple error types with one except block

--- AUTHORIZED FUNCTIONS ---
 • print()
 • open()
 • close()
 • int()
"""

def garden_operations() -> None:
    """Function with tests for different predefined exception errors"""
    print("Testing ValueError...")
    try:
        string: str = "Hola"
        int(string)
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    print()
    print("Testing ZeroDivisionError...")
    try:
        print(10 / 0)
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    print()
    print("Testing FileNotFoundError...")
    try:
        open("Hola.txt", "r")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'Hola.txt'")
    print()
    print("Testing KeyError...")
    try:
        dictionary = {
            "Hola": "Mundo"
        }
        print(dictionary["Plant"])
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'")
    print()
    print("Testing multiple errors together...")
    try:
        string = "Hola"
        int(string)
        print(10 / 0)
        open("Hola.txt", "r")
        dictionary = {
            "Hola": "Mundo"
        }
        print(dictionary["Plant"])
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")
    return


def test_error_types() -> None:
    """Function to see the errors types"""
    print("=== Garden Error Types Demo ===")
    print()
    garden_operations()
    print()
    print("All error types tested successfully!")
    return


if __name__ == "__main__":
    test_error_types()
