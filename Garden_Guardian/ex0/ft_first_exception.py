def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    for temp_str in ["25", "abc"]:
        print(f"Input data is '{temp_str}'")
        try:
            result = input_temperature(temp_str)
            print(f"Temperature is now {result}°C\n")
        except ValueError as txt_error:
            print(f"Caught input_temperature error: {txt_error}\n")
    print("All tests completed - program didn't crash!")


def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


if __name__ == "__main__":
    test_temperature()
