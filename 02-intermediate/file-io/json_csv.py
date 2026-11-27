"""
Topic: json_csv | Concept: file-io | Stage: 02-intermediate
Run:   python3 02-intermediate/file-io/json_csv.py

Explore:
* json.dumps / json.loads for strings, json.dump / json.load for files
* indent= and sort_keys= for readable output
* Types that JSON can't hold (dates, sets) need a default= converter
* csv.DictWriter / csv.DictReader map rows to dicts
* Open CSV files with newline="" so line endings are not doubled
This lesson writes only inside a temporary folder that is deleted at the end.
"""

import csv
import json
import tempfile
from datetime import date
from pathlib import Path

PEOPLE = [
    {"name": "ann", "age": 31, "city": "Pune"},
    {"name": "bob", "age": 25, "city": "Delhi"},
]


def main() -> None:
    print("Topic: JSON and CSV")

    text = json.dumps(PEOPLE[0], indent=2, sort_keys=True)
    print(f"json.dumps ->\n{text}")
    print(f"json.loads -> {json.loads(text)['name']}")

    try:
        json.dumps({"when": date(2026, 1, 1)})
    except TypeError as err:
        print(f"date -> TypeError: {err}")
    print(f"with default=str -> {json.dumps({'when': date(2026, 1, 1)}, default=str)}")

    with tempfile.TemporaryDirectory() as tmp:
        json_path = Path(tmp) / "people.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(PEOPLE, f)
        with open(json_path, encoding="utf-8") as f:
            print(f"json file round trip equal: {json.load(f) == PEOPLE}")

        csv_path = Path(tmp) / "people.csv"
        with open(csv_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "age", "city"])
            writer.writeheader()
            writer.writerows(PEOPLE)
        print(f"csv file ->\n{csv_path.read_text(encoding='utf-8')}", end="")

        with open(csv_path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                print(f"  {row['name']} is {row['age']} (CSV values are strings: {type(row['age']).__name__})")


if __name__ == "__main__":
    main()
