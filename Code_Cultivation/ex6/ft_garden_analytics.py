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
        self._stats = Plant.Statistics()

    class Statistics:
        def __init__(self) -> None:
            self._stat_grow = 0
            self._stat_age = 0
            self._stat_show = 0

        def add_grow(self) -> None:
            self._stat_grow += 1

        def add_age(self) -> None:
            self._stat_age += 1

        def add_show(self) -> None:
            self._stat_show += 1

        def show_stats(self) -> None:
            print(f"Stats: {self._stat_grow} grow, "
                  f"{self._stat_age} age, "
                  f"{self._stat_show} show")

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, "
              f"{self._age} days old")
        self._stats.add_show()

    def grow(self, days: int) -> None:
        self._height += days * self._grow
        self._stats.add_grow()

    def age(self, day: int) -> None:
        self._age += day
        self._stats.add_age()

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

    @staticmethod
    def older_than_a_year(days: int) -> bool:
        return days > 365

    @classmethod
    def unknown(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)


class Flower(Plant):

    def __init__(self, name: str, height: float, age: int,
                 grow: float, color: str, bloom: bool) -> None:
        super().__init__(name, height, age, grow)
        self._color = color
        self._bloom = bloom

    def bloom(self) -> None:
        if not self._bloom:
            self._bloom = True
        print(f"[asking the {self._name.lower()} to grow and bloom]")

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloom:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int,
                 grow: float, color: str, bloom: bool,
                 seed: int) -> None:
        super().__init__(name, height, age, grow, color, bloom)
        self._seed = seed

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seed}")

    def bloom(self) -> None:
        if not self._bloom:
            self._bloom = True
            self._seed += 42


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 grow: float, trunk_diameter: float) -> None:
        super().__init__(name, height, age, grow)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree.Statistics
        self._stats = Tree.Statistics()

    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._stat_shade = 0

        def add_shade(self) -> None:
            self._stat_shade += 1

        def show_stats(self) -> None:
            super().show_stats()
            print(f"{self._stat_shade} shade")

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]\n"
              f"Tree {self._name} now produces a shade of {self._height}cm"
              f" long and {self._trunk_diameter}cm wide.")
        self._stats.add_shade()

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


def show_stats(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.show_stats()


def ft_garden_analytics() -> None:
    nbr = 20
    print("=== Garden statistics ===\n"
          "=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.older_than_a_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.older_than_a_year(400)}")
    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 10, 1.0, "red", False)
    rose.show()
    show_stats(rose)
    rose.bloom()
    rose.grow(8)
    rose.show()
    show_stats(rose)
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 0.0, 5.0)
    oak.show()
    show_stats(oak)
    oak.produce_shade()
    show_stats(oak)
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, 1.5, "yellow", False, 0)
    sunflower.show()
    print(f"[make {sunflower._name.lower()} grow, age and bloom]")
    sunflower.bloom()
    sunflower.grow(nbr)
    sunflower.age(nbr)
    sunflower.show()
    show_stats(sunflower)
    print("\n=== Anonymous")
    unknown = Plant.unknown()
    unknown.show()
    show_stats(unknown)


if __name__ == "__main__":
    ft_garden_analytics()
