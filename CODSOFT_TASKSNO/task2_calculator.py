"""
CodSoft Internship - Task 2: Calculator
A menu-driven calculator supporting basic arithmetic operations.
Run: python task2_calculator.py
"""


def get_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def calculate(first, second, operator):
    if operator == "+":
        return first + second
    if operator == "-":
        return first - second
    if operator == "*":
        return first * second
    if operator == "/":
        if second == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return first / second
    if operator == "%":
        if second == 0:
            raise ZeroDivisionError("Modulo by zero is not allowed.")
        return first % second
    if operator == "**":
        return first ** second
    raise ValueError("Unsupported operation.")


def format_number(number):
    return f"{number:g}"


def main():
    history = []
    operations = {"+", "-", "*", "/", "%", "**"}

    while True:
        print("\n============= PYTHON CALCULATOR =============")
        print("Operations: +  -  *  /  %  **")
        print("1. Calculate")
        print("2. View calculation history")
        print("3. Clear history")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            first = get_number("Enter the first number: ")
            operator = input("Enter operation (+, -, *, /, %, **): ").strip()
            if operator not in operations:
                print("Invalid operator.")
                continue
            second = get_number("Enter the second number: ")

            try:
                result = calculate(first, second, operator)
                expression = (
                    f"{format_number(first)} {operator} "
                    f"{format_number(second)} = {format_number(result)}"
                )
                print(f"Result: {expression}")
                history.append(expression)
            except (ZeroDivisionError, OverflowError) as error:
                print(f"Calculation error: {error}")

        elif choice == "2":
            if not history:
                print("No calculations in this session.")
            else:
                print("\n--- Calculation History ---")
                for index, item in enumerate(history, start=1):
                    print(f"{index}. {item}")
        elif choice == "3":
            history.clear()
            print("History cleared.")
        elif choice == "0":
            print("Thank you for using the calculator.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
