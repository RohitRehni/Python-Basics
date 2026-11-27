"""
Topic: json_encoding | Concept: json | Stage: 05-integrations
Run:   python3 05-integrations/json/json_encoding.py   (stdlib only, no services)

Explore:
* json.dumps / loads for strings, json.dump / load for files
* JSON has no datetime, Decimal, set or tuple: you choose how to encode them
* A custom JSONEncoder (or default=) handles extra types
* dataclasses.asdict turns a dataclass into a dict; rebuild it with **data
* indent= and sort_keys= for readable, stable output
* Malformed input raises json.JSONDecodeError with a line and column
"""

import json
from dataclasses import asdict, dataclass, field
from datetime import date, datetime, timezone
from decimal import Decimal


@dataclass
class Reading:
    meter: str
    kwh: Decimal
    taken_at: datetime


@dataclass
class Customer:
    name: str
    since: date
    tags: set = field(default_factory=set)
    readings: list = field(default_factory=list)

    @classmethod
    def from_json(cls, data):
        return cls(
            name=data["name"],
            since=date.fromisoformat(data["since"]),
            tags=set(data["tags"]),
            readings=[Reading(r["meter"], Decimal(r["kwh"]), datetime.fromisoformat(r["taken_at"]))
                      for r in data["readings"]],
        )


class AppEncoder(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, (datetime, date)):
            return o.isoformat()
        if isinstance(o, Decimal):
            return str(o)  # a string keeps every digit; a float would round
        if isinstance(o, set):
            return sorted(o)
        return super().default(o)


def main() -> None:
    print("Topic: JSON encoding and decoding")
    customer = Customer(
        name="Asha", since=date(2024, 5, 1), tags={"solar", "prepaid"},
        readings=[Reading("M1", Decimal("12.345"), datetime(2026, 11, 1, 6, 0, tzinfo=timezone.utc))])

    try:
        json.dumps(asdict(customer))
    except TypeError as err:
        print(f"plain json.dumps fails: {err}")

    text = json.dumps(asdict(customer), cls=AppEncoder, indent=2, sort_keys=True)
    print("encoded with AppEncoder:")
    print(text)

    back = Customer.from_json(json.loads(text))
    print(f"decoded back equal to original: {back == customer}")
    assert back == customer

    try:
        json.loads('{"name": "Asha",, }')
    except json.JSONDecodeError as err:
        print(f"bad JSON -> {err.msg} at line {err.lineno} column {err.colno}")


if __name__ == "__main__":
    main()
