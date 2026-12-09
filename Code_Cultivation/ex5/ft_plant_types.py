class Plant:
    _name: str
    _height: float
    _age: int

    def set_height(self, value: float, from_init: bool = False) -> None:
        if value < 0:
            print(f"{self._name}: Error, height can’t be negative\n"
                  "Height update rejected")
        else:
            self._height = value
            if not from_init:
                print(f"Height updated: {self._height}cm")

    def set_age(self, value: int, from_init: bool = False) -> None:
        if value < 0:
            print(f"{self._name}: Error, age can’t be negative\n"
                  "Age update rejected")
        else:
            self._age = value
            if not from_init:
                print(f"Age updated: {self._age} days")

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height, True)
        self.set_age(age, True)


class Flower(Plant):
    _color: str
    _bloomed: bool

    def __init__(self, name: str, height: float, age: int,
                 color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        self._bloomed = True
        print(f"[asking the {self._name.lower()} to bloom]")

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if not self._bloomed:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")


class Tree(Plant):
    _trunk_diameter: float

    def __init__(self, name: str, height: float, age: int,
                 diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = diameter

    def shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]\n"
              f"Tree {self._name} now produces a shade of "
              f"{self._height}cm long"
              f" and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    _harvest_season: str
    _nutritional_value: int

    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def grow(self, days: int) -> None:
        print(f"[make {self._name.lower()} grow and age for {days} days]")
        self._height += days * 2.1
        self._age += days
        self._nutritional_value += days

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}\n"
              f"Nutritional value: {self._nutritional_value}")


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    rose.show()
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    oak.shade()
    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    tomato.grow(20)
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
