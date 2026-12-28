def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    i = 0
    while i <= 4:
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
            print("Operation completed successfully")
        except ValueError as txt_error:
            print(f"Caught ValueError: {txt_error}")
        except ZeroDivisionError as txt_error:
            print(f"Caught ZeroDivisionError: {txt_error}")
        except FileNotFoundError as txt_error:
            print(f"Caught FileNotFoundError: {txt_error}")
        except TypeError as txt_error:
            print(f"Caught TypeError: {txt_error}")
        i += 1

    print("\nAll error types tested successfully!")


def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        result = int("abc")
    elif operation_number == 1:
        result = 10/ 0
    elif operation_number == 2:
        result = open("/non/existent/file")
    elif operation_number == 3:
        result = "abc" + 0
    elif operation_number == 4:
        result = 42 + 0

if __name__ == "__main__":
    test_error_types()
