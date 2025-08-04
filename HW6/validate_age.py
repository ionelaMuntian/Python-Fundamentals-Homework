def check_age(age_input):
    try:
        if age_input == "":
            raise ValueError("Empty input is not allowed.")

        age = int(age_input)

        if age < 0:
            raise ValueError("Age cannot be negative.")
        elif age > 120:
            raise ValueError("Age is unrealistically high.")
        else:
            print(f"Valid age entered: {age}")

    except ValueError as ve:
        print("ValueError:", ve)
    except TypeError as te:
        print("TypeError:", te)
    except Exception as e:
        print("Unhandled exception:", e)
    finally:
        print("Validation complete.")


# Test with various cases
check_age("25")  # Valid
check_age("-10")  # Negative
check_age("abc")  # Not a number
check_age("130")  # Too high
check_age("")  # Empty string
