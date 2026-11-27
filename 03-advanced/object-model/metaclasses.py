"""
Topic: metaclasses | Concept: object-model | Stage: 03-advanced
Run:   python3 03-advanced/object-model/metaclasses.py

Explore:
* Classes are objects too; their type is `type`
* type(name, bases, namespace) builds a class at runtime
* A metaclass customises class creation (subclass of type, __new__)
* __init_subclass__ covers most metaclass use cases more simply
* Rarely needed in app code; frameworks (ORMs, plugin systems) use them
"""


class PluginMeta(type):
    registry: dict[str, type] = {}

    def __new__(mcls, name, bases, namespace):
        cls = super().__new__(mcls, name, bases, namespace)
        if bases:  # skip the base class itself
            if "run" not in namespace:
                raise TypeError(f"plugin {name} must define run()")
            mcls.registry[name.lower()] = cls
        return cls


class Plugin(metaclass=PluginMeta):
    pass


class Export(Plugin):
    def run(self) -> str:
        return "exporting"


class Backup(Plugin):
    def run(self) -> str:
        return "backing up"


class Shape:
    kinds: list[str] = []

    def __init_subclass__(cls, kind: str = "", **kwargs) -> None:
        super().__init_subclass__(**kwargs)
        cls.kind = kind or cls.__name__.lower()
        Shape.kinds.append(cls.kind)


class Circle(Shape, kind="round"):
    pass


class Box(Shape):
    pass


def main() -> None:
    print("Topic: metaclasses")

    print(f"type(42) = {type(42).__name__}, type(int) = {type(int).__name__}, type(Export) = {type(Export).__name__}")

    Point = type("Point", (), {"x": 0, "show": lambda self: f"Point(x={self.x})"})
    print(f"class built with type(): {Point().show()}")

    print(f"plugin registry = {list(PluginMeta.registry)}")
    for name, cls in PluginMeta.registry.items():
        print(f"  {name}: {cls().run()}")

    try:
        class Broken(Plugin):  # noqa: F841
            pass
    except TypeError as err:
        print(f"metaclass check -> {err}")

    print(f"__init_subclass__ kinds = {Shape.kinds}, Circle.kind = {Circle.kind}")


if __name__ == "__main__":
    main()
