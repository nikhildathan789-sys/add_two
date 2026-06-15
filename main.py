# main.py

def add_numbers(num1, num2):
    """
    Adds two numbers together.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The sum of the two numbers.
    """
    return num1 + num2


def main():
    # Get user input
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    # Perform addition and display result
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is {result}")


if __name__ == "__main__":
    main()