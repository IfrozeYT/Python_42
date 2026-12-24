def garden_operations(operation_number: int) -> None:
    """Trigger different built-in exceptions based on operation_number."""
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 1 / 0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        _ = "plant" + 42


def test_error_types() -> None:
    """Demonstrate catching specific and multiple exception types."""
    print("=== Garden Error Types Demo ===\n")

    for op in range(5):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print("\nTesting multiple errors together...")
    for op in (0, 1):
        try:
            garden_operations(op)
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError):
            print("Caught an error, but program continues!")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
