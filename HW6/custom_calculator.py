def calculate(*numbers, operation='+'):
    if not numbers:
        return 0

    try:
        result = numbers[0]
        for num in numbers[1:]:
            if operation == '+':
                result += num
            elif operation == '-':
                result -= num
            elif operation == '*':
                result *= num
            elif operation == '/':
                if num == 0:
                    raise ZeroDivisionError("Cannot divide by zero.")
                result /= num
            else:
                raise ValueError("Unsupported operation.")
        return result
    except ZeroDivisionError as zde:
        return str(zde)
    except Exception as e:
        return str(e)

# Test cases
print("Positional:", calculate(2, 3, 4))                 # Default + => 9
print("Named op *:", calculate(2, 3, 4, operation='*'))  # 24
print("Named op /:", calculate(10, 0, operation='/'))    # Handle div by 0
print("No numbers:", calculate(operation='-'))          # 0
