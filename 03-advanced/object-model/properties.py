"""
Topic: properties | Concept: object-model | Stage: 03-advanced
Run:   python3 03-advanced/object-model/properties.py

Explore:
* @property turns a method into an attribute read
* .setter for validation, .deleter for cleanup
* Computed (derived) attributes that stay in sync
* Read-only attributes: a property with no setter
* Start with plain attributes; switch to a property later without changing callers
"""


class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius  # uses the setter

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError(f"{value} is below absolute zero")
        self._celsius = value

    @celsius.deleter
    def celsius(self) -> None:
        print("  deleting the reading")
        del self._celsius

    @property
    def fahrenheit(self) -> float:  # computed, read-only
        return self._celsius * 9 / 5 + 32


def main() -> None:
    print("Topic: properties")

    t = Temperature(25)
    print(f"{t.celsius} C = {t.fahrenheit} F")

    t.celsius = 100
    print(f"after update: {t.celsius} C = {t.fahrenheit} F")

    try:
        t.celsius = -300
    except ValueError as err:
        print(f"setter validation -> {err}")

    try:
        t.fahrenheit = 50
    except AttributeError as err:
        print(f"read-only -> {err}")

    del t.celsius
    print(f"has _celsius after delete: {hasattr(t, '_celsius')}")
    print(f"property object on the class: {type(Temperature.__dict__['celsius']).__name__}")


if __name__ == "__main__":
    main()
