"""A gradebook stored as JSON."""
import json


class GradebookError(Exception):
    pass


def load(path):
    try:
        with open(path, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        raise GradebookError(f"{path} is not valid JSON")
    if not isinstance(data, dict):
        raise GradebookError(f"{path} does not hold a gradebook")
    return data


def save(path, book):
    with open(path, "w") as file:
        json.dump(book, file, indent=2)


def add_mark(book, name, mark):
    name = name.strip().title()
    if not name:
        raise GradebookError("name cannot be empty")
    if not 0 <= mark <= 100:
        raise GradebookError("mark must be from 0 to 100")
    book.setdefault(name, []).append(mark)
    return name


def average(marks):
    return sum(marks) / len(marks) if marks else 0.0


def ranking(book):
    """List of (name, average), best first."""
    rows = [(name, average(marks)) for name, marks in book.items()]
    return sorted(rows, key=lambda row: (-row[1], row[0]))
