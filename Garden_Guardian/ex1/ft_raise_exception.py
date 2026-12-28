def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    for temp_str in ["25", "abc", "100", "-50"]:
        print(f"Input data is '{temp_str}'")
        try:
            result = input_temperature(temp_str)
            print(f"Temperature is now {result}°C\n")
        except ValueError as txt_error:
            print(f"Caught input_temperature error: {txt_error}\n")
    print("All tests completed - program didn't crash!")


def input_temperature(temp_str: str) -> int:
    result = int(temp_str)
    if result > 40:
        raise ValueError(f"{result}°C is too hot for plants (max 40°C)")
    elif result < 0:
        raise ValueError(f"{result}°C is too cold for plants (min 0°C)")
    return (result)


if __name__ == "__main__":
    test_temperature()
