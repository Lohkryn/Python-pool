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

    def created(self) -> None:
        print("Plant created: ", end="")
        self.show()

    def current(self) -> None:
        print("Current state: ", end="")
        self.show()

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height, True)
        self.set_age(age, True)
        self.created()
        print("")


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    rose.set_height(25.0)
    rose.set_age(30)
    print("")
    rose.set_height(-5)
    rose.set_age(-5)
    print("")
    rose.current()


if __name__ == "__main__":
    ft_garden_security()
