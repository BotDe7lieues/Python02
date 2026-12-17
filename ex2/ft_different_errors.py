#!/usr/bin/env python3

def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("notanint")
    if operation_number == 1:
        10 / 0
    if operation_number == 2:
        open("/non/existent/file")
    if operation_number == 3:
        "hi" + 15  # type: ignore
    return


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for i in (0, 1, 2, 3, 4):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        else:
            print("Operation completed successfully")
        print()
    # print("Testing multiple errors together...")
    for i in (0, 1, 2, 3):
        try:
            garden_operations(i)
        except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError):
            pass
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
