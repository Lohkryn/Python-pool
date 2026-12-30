class Plant():
    _name: str
    _humidity: int

    def __init__(self, name: str, humidity: int) -> None:
        self._name = name
        self._humidity = humidity

    def water_level(self, water_tank: int) -> int:
        if (self._humidity < 60):
            if (water_tank == 0):
                raise PlantError(f"The {self._name} plant is wilting!")
            else:
                self._humidity += 1
                water_tank -= 1
                return water_tank
        return water_tank


class GardenError(Exception):
    def __init__(self, message: str = "Unknown GardenError") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown PlantError") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown WaterError") -> None:
        GardenError.__init__(self, message)


def check_tank(water_tank: int) -> None:
    if water_tank == 0:
        raise WaterError("Not enough water in the tank!")


def custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")
    water_tank = 0
    tomato = Plant("tomato", 2)
    print("\nTesting PlantError...")
    try:
        water_tank = tomato.water_level(water_tank)
    except PlantError as txt_error:
        print(f"Caught PlantError: {txt_error}")
    print("\nTesting WaterError...")
    try:
        check_tank(water_tank)
    except WaterError as txt_error:
        print(f"Caught WaterError: {txt_error}")
    print("\nTesting catching all garden errors...")
    try:
        water_tank = tomato.water_level(water_tank)
    except GardenError as txt_error:
        print(f"Caught GardenError: {txt_error}")
    try:
        check_tank(water_tank)
    except GardenError as txt_error:
        print(f"Caught GardenError: {txt_error}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    custom_errors()
