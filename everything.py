"""A runnable, beginner-friendly tour of core Python.

Run ``python everything.py`` to run every example, ``python everything.py --list``
to see the lessons, or ``python everything.py --lesson functions`` to run one.

Python is too large to fit in one file: this guide covers the foundations and
points toward the habits that make it possible to keep learning.
"""

import argparse
import asyncio
import json
import re
import tempfile
from collections import Counter, deque
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Dict, Generator, Iterable, List, Optional, Tuple


def heading(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def lesson_basics() -> None:
    heading("1. Values, variables, and basic types")
    name = "Ada"
    age = 36
    height = 1.65
    is_learning = True
    nothing = None

    print(name, type(name).__name__)
    print(age, type(age).__name__)
    print(height, type(height).__name__)
    print(is_learning, type(is_learning).__name__)
    print(nothing, type(nothing).__name__)
    print("A variable is a name referring to a value.")
    print("Use descriptive names: total_price is clearer than tp.")

    whole_number = int("42")
    decimal_number = float("3.5")
    print("Convert deliberately:", whole_number, decimal_number)
    print("Truth values:", bool(0), bool("Python"))


def lesson_operators() -> None:
    heading("2. Operators")
    a, b = 17, 5
    print("arithmetic:", a + b, a - b, a * b, a / b)
    print("integer division, remainder, power:", a // b, a % b, 2**5)
    print("comparisons:", a > b, a == b, a != b)
    print("boolean logic:", (a > 10) and (b < 10), not (a == b))
    print("membership:", "Py" in "Python")
    print("Identity asks whether these are the same object; use `is None`.")
    value = None
    print(value is None)


def lesson_strings() -> None:
    heading("3. Strings")
    language = "Python"
    phrase = f"{language} is readable; 2 + 3 = {2 + 3}."
    print(phrase)
    print("Slice:", language[0:3], "| last:", language[-1])
    print("Methods:", "  hello ".strip().upper(), "one,two".split(","))
    print("Join:", " / ".join(["learn", "practice", "repeat"]))
    print("Strings are immutable: methods return new strings.")
    print("Line one\nLine two\t(tab)")


def lesson_collections() -> None:
    heading("4. Lists, tuples, sets, and dictionaries")
    fruits = ["apple", "pear"]
    fruits.append("plum")
    fruits[0] = "apricot"
    print("List (ordered, changeable):", fruits)

    point = (3, 4)
    x, y = point
    print("Tuple (ordered, usually fixed):", point, "unpacked as", x, y)

    unique_numbers = {2, 2, 3, 4}
    unique_numbers.add(5)
    print("Set (unique values):", sorted(unique_numbers))

    person = {"name": "Ada", "language": "Python"}
    person["level"] = "beginner"
    print("Dictionary (key/value):", person)
    print("Safe lookup:", person.get("favorite_color", "not set"))

    print("List is mutable; copy before changing if the original must stay intact.")
    original = [1, 2]
    changed = original.copy()
    changed.append(3)
    print("Original:", original, "Copy:", changed)


def lesson_conditions_and_loops() -> None:
    heading("5. Decisions and loops")
    temperature = 18
    if temperature >= 25:
        message = "warm"
    elif temperature >= 10:
        message = "mild"
    else:
        message = "cold"
    print("The weather is", message)

    for number in range(3):
        print("for loop:", number)

    countdown = 2
    while countdown > 0:
        print("while loop:", countdown)
        countdown -= 1

    for item in ["skip", "keep", "stop"]:
        if item == "skip":
            continue
        if item == "stop":
            break
        print("continue/break:", item)

    for index, item in enumerate(["first", "second"], start=1):
        print(index, item)


def lesson_functions() -> None:
    heading("6. Functions and arguments")

    def greet(name: str, greeting: str = "Hello") -> str:
        """Return a greeting. Parameters can have defaults and type hints."""
        return f"{greeting}, {name}!"

    def summarize(*numbers: int, label: str = "total") -> str:
        """Collect extra positional arguments in a tuple."""
        return f"{label}: {sum(numbers)}"

    def show_options(**options: str) -> Dict[str, str]:
        """Collect extra named arguments in a dictionary."""
        return options

    print(greet("Sam"))
    print(greet("Sam", greeting="Welcome"))
    print(summarize(2, 3, 4, label="sum"))
    print(show_options(color="blue", mode="practice"))

    def add_tag(tag: str, tags: Optional[List[str]] = None) -> List[str]:
        # Avoid mutable default arguments such as tags=[].
        if tags is None:
            tags = []
        tags.append(tag)
        return tags

    print("Fresh list each call:", add_tag("new"), add_tag("also new"))
    print("A function can return a value for its caller to reuse.")


def lesson_comprehensions() -> None:
    heading("7. Comprehensions")
    numbers = [1, 2, 3, 4, 5]
    squares = [number * number for number in numbers]
    even_squares = [number * number for number in numbers if number % 2 == 0]
    lookup = {number: number * number for number in numbers}
    initials = {word[0] for word in ["apple", "apricot", "pear"]}
    print("Squares:", squares)
    print("Even squares:", even_squares)
    print("Dictionary comprehension:", lookup)
    print("Set comprehension:", initials)
    print("Keep comprehensions simple; ordinary loops are clearer when logic grows.")


def lesson_exceptions() -> None:
    heading("8. Errors and exceptions")
    try:
        result = 10 / 0
    except ZeroDivisionError as error:
        print("Handle the specific expected error:", error)
    else:
        print("Runs only when no exception happened:", result)
    finally:
        print("finally runs whether or not an exception happened.")

    def parse_positive_integer(text: str) -> int:
        number = int(text)
        if number <= 0:
            raise ValueError("number must be positive")
        return number

    for candidate in ["12", "0", "not a number"]:
        try:
            print(candidate, "->", parse_positive_integer(candidate))
        except ValueError as error:
            print(candidate, "-> invalid:", error)


def lesson_files_and_json() -> None:
    heading("9. Files, paths, and JSON")
    # A temporary directory keeps this lesson from leaving practice files behind.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "notes.json"
        data = {"topic": "Python", "completed": False, "items": [1, 2, 3]}
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        loaded = json.loads(path.read_text(encoding="utf-8"))
        print("File path:", path.name)
        print("Read JSON back:", loaded)
        print("Path objects help build platform-independent file paths.")
    print("Use `with` so files/resources are closed even if an error occurs.")


def lesson_strings_regex() -> None:
    heading("10. Regular expressions")
    text = "Contact team@example.com or help@example.org"
    emails = re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text)
    print("Found:", emails)
    match = re.fullmatch(r"item-(\d+)", "item-42")
    if match:
        print("Captured number:", int(match.group(1)))
    print("Use regular expressions for patterns; ordinary string methods for simple tasks.")


@dataclass
class Book:
    title: str
    author: str
    pages: int

    @property
    def is_long(self) -> bool:
        return self.pages >= 300


def lesson_classes() -> None:
    heading("11. Classes, objects, and dataclasses")

    class CounterBox:
        def __init__(self, start: int = 0) -> None:
            self.value = start

        def increment(self, amount: int = 1) -> int:
            self.value += amount
            return self.value

    counter = CounterBox()
    print("Object state:", counter.increment(), counter.increment(4))

    book = Book("A Study in Python", "A. Learner", 320)
    print("Dataclass:", book)
    print("Property:", book.is_long)
    print("Use classes when related data and behavior belong together.")


def lesson_generators() -> None:
    heading("12. Iterables, iterators, and generators")

    def countdown(start: int) -> Generator[int, None, None]:
        while start > 0:
            yield start
            start -= 1

    values: Iterable[int] = countdown(3)
    print("Generator values:", list(values))
    print("A generator produces values on demand rather than storing them all.")

    words = ["red", "green", "blue"]
    iterator = iter(words)
    print("next():", next(iterator), next(iterator))


def lesson_decorators_context_managers() -> None:
    heading("13. Decorators and context managers")

    def announce(function):
        def wrapper(*args, **kwargs):
            print("Calling", function.__name__)
            return function(*args, **kwargs)

        return wrapper

    @announce
    def double(number: int) -> int:
        return number * 2

    print("Decorated result:", double(6))

    @contextmanager
    def practice_session(topic: str):
        print("Starting:", topic)
        try:
            yield
        finally:
            print("Finished:", topic)

    with practice_session("context managers"):
        print("Work happens inside the with block.")
    print("A context manager manages setup and cleanup around a block.")


def lesson_standard_library() -> None:
    heading("14. Useful standard-library tools")
    counts = Counter("mississippi")
    print("Counter:", counts.most_common(2))

    tasks = deque(["read", "practice"])
    tasks.append("review")
    print("Deque queue:", tasks.popleft(), list(tasks))
    print("Date:", date.today().isoformat())
    print("These modules ship with Python; check the official library reference.")


def lesson_testing() -> None:
    heading("15. Testing with assertions")

    def area(width: float, height: float) -> float:
        return width * height

    assert area(3, 4) == 12
    assert area(0, 5) == 0
    print("Two small checks passed.")
    print("For real projects, learn unittest or pytest and test edge cases too.")


async def fetch_lesson_name() -> str:
    await asyncio.sleep(0)
    return "async functions pause at await and let other work run"


def lesson_async() -> None:
    heading("16. Asynchronous Python")
    print(asyncio.run(fetch_lesson_name()))
    print("Async helps with many waiting tasks; it does not make CPU work faster.")


def lesson_types_and_modules() -> None:
    heading("17. Type hints, modules, and entry points")

    def average(values: List[float]) -> Optional[float]:
        if not values:
            return None
        return sum(values) / len(values)

    coordinates: Tuple[float, float] = (2.5, 7.0)
    grades: Dict[str, int] = {"Ada": 95}
    print("Typed values:", coordinates, grades)
    print("Average:", average([80.0, 90.0, 100.0]))
    print("Hints help people and tools; Python does not enforce them automatically.")
    print("A module is a .py file; `if __name__ == '__main__'` marks direct execution.")


LESSONS = {
    "basics": lesson_basics,
    "operators": lesson_operators,
    "strings": lesson_strings,
    "collections": lesson_collections,
    "loops": lesson_conditions_and_loops,
    "functions": lesson_functions,
    "comprehensions": lesson_comprehensions,
    "exceptions": lesson_exceptions,
    "files": lesson_files_and_json,
    "regex": lesson_strings_regex,
    "classes": lesson_classes,
    "generators": lesson_generators,
    "decorators": lesson_decorators_context_managers,
    "stdlib": lesson_standard_library,
    "testing": lesson_testing,
    "async": lesson_async,
    "types": lesson_types_and_modules,
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Python learning guide.")
    parser.add_argument(
        "--lesson",
        choices=sorted(LESSONS),
        help="run one lesson instead of all lessons",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="list lesson names without running them",
    )
    args = parser.parse_args()

    if args.list:
        print("Lessons:")
        for lesson_name in LESSONS:
            print(" -", lesson_name)
        return

    selected = {args.lesson: LESSONS[args.lesson]} if args.lesson else LESSONS
    for lesson in selected.values():
        lesson()

    heading("How to keep learning")
    print("1. Read one lesson, then run only that lesson with --lesson NAME.")
    print("2. Change an example and predict the result before running it again.")
    print("3. Rebuild the example from memory, then explain each line aloud.")
    print("4. Do the exercises below without looking at the example first.")
    print("5. Build small projects, read documentation, and learn from errors.")
    print("\nExercises:")
    print("- basics: store your name and birth year; calculate your age.")
    print("- collections: make a shopping list and add/remove an item.")
    print("- loops: print the numbers 1 through 10 and their squares.")
    print("- functions: write a function that converts Celsius to Fahrenheit.")
    print("- files: save a small dictionary as JSON and load it again.")
    print("- classes: create a Dog class with a name and a bark method.")
    print("- testing: write three assertions for your temperature converter.")


if __name__ == "__main__":
    main()