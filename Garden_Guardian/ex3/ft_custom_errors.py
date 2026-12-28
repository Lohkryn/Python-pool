class GardenError(Exception):
    def __init__(self, message: str = ""):
        Exception.__init__(self, message)

class PlantError(GardenError):
    def __init__(self, message: str = f"Caught PlantError: The {self.name}plant is wilting!"):
        Exception.__init__(self, message)

class WaterError(GardenError):
    def __init__(self, message: str = "Caught WaterError: Not enough water in the tank!"):
        Exception.__init__(self, message)

if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print

