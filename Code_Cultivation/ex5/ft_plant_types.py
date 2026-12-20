class Plant:

    def __init__(self, name: str, height: float,
                 age: int, grow: float) -> None:
        self._name = name
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age
        self._grow = grow

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, "
              f"{self._age} days old")

    def grow(self, days: int) -> None:
        self._height += days * self._grow

    def age(self, day: int) -> None:
        self._age += day

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can’t be negative\n"
                  "Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {round(height)}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can’t be negative\n"
                  "Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")


class Flower(Plant):

    def __init__(self, name: str, height: float, age: int,
                 grow: float, color: str, bloom: bool) -> None:
        super().__init__(name, height, age, grow)
        self._color = color
        self._bloom = bloom

    def bloom(self) -> None:
        if not self._bloom:
            self._bloom = True
        print(f"[asking the {self._name} to bloom]")

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloom:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):

    def __init__(self, name: str, height: float, age: int,
                 grow: float, trunk_diameter: float) -> None:
        super().__init__(name, height, age, grow)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]\n"
              f"Tree {self._name} now produces a shade of {self._height}cm"
              f" long and {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grow: float, harvest_season: str) -> None:
        super().__init__(name, height, age, grow)
        self._harvest_season = harvest_season
        self._nutritional_value = 0.0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}\n"
              f"Nutritional value: {round(self._nutritional_value)}")

    def grow(self, days: int) -> None:
        super().grow(days)
        self._nutritional_value += days / 2

    def age(self, age: int) -> None:
        super().age(age)
        self._nutritional_value += age / 2


def ft_plant_types() -> None:
    nbr = 20
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, 0.0, "red", False)
    rose.show()
    rose.bloom()
    rose.show()
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 0.0, 5.0)
    oak.show()
    oak.produce_shade()
    print("")
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, 2.1, "April")
    tomato.show()
    tomato.grow(nbr)
    print(f"[make tomato grow and age for {nbr} days]")
    tomato.age(nbr)
    tomato.show()


if __name__ == "__main__":
    ft_plant_types()
