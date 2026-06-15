# Additions class to perform addition operation
class Addition:
    def add(self, num1, num2):
        return num1 + num2


def main():
    # Create an instance of the Addition class
    addition = Addition()

    # Test the addition function
    result = addition.add(10, 20)
    print("Result: ", result)


if __name__ == "__main__":
    main()