"""Practice 2: Simple calculator using functions."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: cannot divide by zero"
    return a / b


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide}
    print("=== Simple Calculator ===")
    while True:
        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice not in operations:
            print("Invalid option. Please choose 1-5.")
            continue
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        print("Result:", operations[choice](a, b))


if __name__ == "__main__":
    main()
