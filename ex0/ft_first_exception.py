"""
========== EXERCISE 0: AGRICULTURAL DATA VALIDATION PIPELINE ==========

--- DESCRIPTION ---
<<<<<<< HEAD
Your smart agriculture data pipeline receives temperature readings from
field sensors.
Sometimes sensors transmit corrupted data or farmers input invalid values
through mobile apps.
Your data validation layer must filter out bad data before it corrupts your
agricultural analytics.
=======
Your smart agriculture data pipeline receives temperature readings from field sensors.
Sometimes sensors transmit corrupted data or farmers input invalid values through mobile apps.
Your data validation layer must filter out bad data before it corrupts your agricultural analytics.
>>>>>>> 21a9d21 (All exercises without docstrings)

--- REQUISITES ---
Write a function **check_temperature(temp_str)** that:
 • Takes a string input from the user
 • Tries to convert it to a number
 • Checks if the temperature is reasonable for plants (0 to 40 degrees)
 • Returns the temperature if it's valid
 • Handles the case when the input isn't a number
 • Handles the case when the temperature is too high or too low

Create a **test_temperature_input()** function that demonstrates:
 • Testing with good input ("25")
 • Testing with bad input ("abc")
 • Testing with extreme values ("100", "-50")
 • Showing how your program keeps running despite errors

--- AUTHORIZED FUNCTIONS ---
 • int()
 • print()
"""

<<<<<<< HEAD

def check_temperature(temp_str: str) -> None:
    """Function that checks that the passed temperature value is good
=======
def check_temperature(temp_str: str) -> None:
    """Function that checks that the passed temperature value is good for the plants
>>>>>>> 21a9d21 (All exercises without docstrings)
    :param temp_str (str): The temperature"""
    print(f"Testing temperature: {temp_str}")
    for i in temp_str:
        if (i < '0' or i > '9') and (i != '-' and i != '+'):
            print(f"Error: '{temp_str}' is not a valid number")
            return
    num: int = int(temp_str)
    if num < 0:
        print(f"Error: {num}°C is too cold for plants (min 0°C)")
        return
    elif num > 40:
        print(f"Error: {num}°C is too hot for plants (max 40°C)")
        return
    else:
        print(f"Temperature {num}°C is perfect for plants!")
        return


def test_temperature_input() -> None:
    """Fucntion with tests to check the errors handling"""
    print("=== Garden Temperature Checker ===")
    print()
    check_temperature("25")
    print()
    check_temperature("abc")
    print()
    check_temperature("100")
    print()
    check_temperature("-50")
    print()
    print("All tests completed - program didn't crash!")
    return


if __name__ == "__main__":
    test_temperature_input()
