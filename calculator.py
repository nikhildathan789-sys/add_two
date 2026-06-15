class Calculator:
    def add(self, num1, num2):
        return num1 + num2


def main():
    calc = Calculator()
    print("Simple Addition Calculator")
    print("---------------------------")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = calc.add(num1, num2)
            print(f"Result: {result}")

            cont = input("Do you want to continue? (yes/no): ")
            if cont.lower() != 'yes':
                break
        except ValueError:
            print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()