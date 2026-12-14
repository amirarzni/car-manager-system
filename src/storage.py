import json
import os
from pathlib import Path

import include.config as cfg
from models.car import Car


class StorageError(Exception):
    """Raised when the data file cannot be read or contains invalid data."""


def default_cars():
    return [
        Car(1, "BMW 530i", "Black", 20000),
        Car(2, "G Class", "Blue", 80000),
        Car(3, "Audi", "Silver", 250000),
    ]


def save_cars(cars, path=None):
    """Write the car list to a JSON file (atomic: temp file + replace)."""
    path = Path(path or cfg.DATA_FILE)
    path.parent.mkdir(parents=True, exist_ok=True)

    tmp_path = path.with_name(path.name + ".tmp")
    with open(tmp_path, "w", encoding="utf-8") as file:
        json.dump([car.to_dict() for car in cars], file, indent=4, ensure_ascii=False)
    os.replace(tmp_path, path)


def load_cars(path=None):
    """
    Load cars from the JSON file.

    - File missing  -> create it with a few sample cars (first run).
    - File invalid  -> move it to '<name>.bak' and raise StorageError.
    """
    path = Path(path or cfg.DATA_FILE)

    if not path.exists():
        cars = default_cars()
        save_cars(cars, path)
        return cars

    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("top-level JSON value must be a list")

        cars = [Car.from_dict(item) for item in data]

        ids = [car.code for car in cars]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate car IDs")

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        backup = path.with_name(path.name + ".bak")
        os.replace(path, backup)
        raise StorageError(
            f"Data file is invalid ({error}). It was saved as '{backup.name}' "
            f"and an empty list was loaded."
        ) from error
    except OSError as error:
        raise StorageError(f"Could not read data file: {error}") from error

    return cars
