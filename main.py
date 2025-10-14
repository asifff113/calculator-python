def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def get_number(prompt):
    while True:
        try:
            user_input = input(prompt).strip()
            if user_input.lower() in ['q', 'quit']:
                return None
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            return None

def get_operator():
    while True:
        try:
            operator = input("Enter operator (+, -, *, /): ").strip()
            if operator in ['+', '-', '*', '/']:
                return operator
            print("Invalid operator. Please enter +, -, *, or /")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            return None

def calculate(num1, operator, num2):
    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)

def main():
    print("Simple Python Calculator")
    print("Enter 'q' or 'quit' as the first number to exit")
    print("-" * 40)
    
    try:
        while True:
            num1 = get_number("Enter first number: ")
            if num1 is None:
                print("Goodbye!")
                break
            
            operator = get_operator()
            if operator is None:
                break
            
            num2 = get_number("Enter second number: ")
            if num2 is None:
                print("Goodbye!")
                break
            
            try:
                result = calculate(num1, operator, num2)
                print(f"Result: {num1} {operator} {num2} = {result}")
            except ZeroDivisionError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
            
            print("-" * 40)
    except KeyboardInterrupt:
        print("\nGoodbye!")

if __name__ == "__main__":
    main()