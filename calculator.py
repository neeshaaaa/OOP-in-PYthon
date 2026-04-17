class Calculator:
    def __init__(self):
        pass

    def get_numbers(self):
        while True:
            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                return a, b
            except ValueError:
                print("Invalid input. Please enter numeric values.")

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error: Division by zero is not allowed"
        return a / b
    
    def power(self, a, b):
        return a ** b

    def show_menu(self):
        print("\n--- Calculator Menu ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Exit")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Choose an option (1-6): ")

            if choice == "6":
                print("Calculator closed.")
                break

            if choice not in ["1", "2", "3", "4", "5"]:
                print("Invalid choice. Try again.")
                continue

            a, b = self.get_numbers()

            if choice == "1":
                result = self.add(a, b)
            elif choice == "2":
                result = self.subtract(a, b)
            elif choice == "3":
                result = self.multiply(a, b)
            elif choice == "4":
                result = self.divide(a, b)
            elif choice == "5":
                result = self.power(a, b)

            print("Result:", result)


# Program starts here
calc = Calculator()
calc.run()
