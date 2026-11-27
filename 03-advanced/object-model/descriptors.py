"""
Topic: descriptors | Concept: object-model | Stage: 03-advanced
Run:   python3 03-advanced/object-model/descriptors.py

Explore:
* A descriptor is a class attribute with __get__ / __set__ (property is one)
* __set_name__ tells the descriptor which attribute name it was given
* One descriptor class can validate many fields, unlike one property each
* Data descriptors (with __set__) win over the instance __dict__
* Methods are descriptors too: that is how `self` gets bound
"""


class Positive:
    def __set_name__(self, owner, name: str) -> None:
        self.public = name
        self.private = "_" + name

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self  # accessed on the class
        return getattr(obj, self.private)

    def __set__(self, obj, value) -> None:
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{self.public} must be a positive number, got {value!r}")
        setattr(obj, self.private, value)


class Product:
    price = Positive()
    quantity = Positive()

    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self) -> float:
        return self.price * self.quantity


def main() -> None:
    print("Topic: descriptors")

    pen = Product("pen", 1.5, 10)
    print(f"{pen.name}: price = {pen.price}, quantity = {pen.quantity}, total = {pen.total()}")
    print(f"instance __dict__ holds the private names: {pen.__dict__}")

    for field, bad in [("price", -1), ("quantity", "ten")]:
        try:
            setattr(pen, field, bad)
        except ValueError as err:
            print(f"validation -> {err}")

    print(f"Product.price on the class is the descriptor: {type(Product.price).__name__}")
    print(f"descriptor knows its name: {Product.quantity.public!r}")

    bound = pen.total  # function.__get__ bound pen as self
    print(f"methods are descriptors: {type(Product.__dict__['total']).__name__} -> {type(bound).__name__}")


if __name__ == "__main__":
    main()
