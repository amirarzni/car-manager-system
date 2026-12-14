import json

import pytest

import include.config as cfg
from models.car import Car
from project import (
    add_car,
    find_car_index,
    next_car_id,
    remove_car,
    sort_cars,
    update_car,
)
from src.display import format_price
from src.storage import StorageError, load_cars, save_cars


@pytest.fixture
def cars():
    return [
        Car(1, "BMW 530i", "Black", 20000),
        Car(2, "G Class", "Blue", 80000),
        Car(3, "Audi", "Silver", 5000),
    ]


@pytest.fixture(autouse=True)
def temp_data_file(tmp_path, monkeypatch):
    """Never touch the real data/cars.json during tests."""
    path = tmp_path / "cars.json"
    monkeypatch.setattr(cfg, "DATA_FILE", path)
    return path


def feed_input(monkeypatch, answers):
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda _="": next(answers))


# ---------- project.py ----------
def test_next_car_id(cars):
    assert next_car_id([]) == 1
    assert next_car_id(cars) == 4
    assert next_car_id(cars[:2] + [Car(10, "X", "Red", 1)]) == 11


def test_find_car_index(cars):
    assert find_car_index(cars, 1) == 0
    assert find_car_index(cars, 3) == 2
    assert find_car_index(cars, 99) == -1
    assert find_car_index([], 1) == -1


def test_sort_cars(cars):
    assert [c.code for c in sort_cars(cars, "1")] == [3, 1, 2]
    assert [c.code for c in sort_cars(cars, "2")] == [2, 1, 3]
    assert [c.code for c in sort_cars(cars[::-1], "3")] == [1, 2, 3]
    assert [c.code for c in cars] == [1, 2, 3]  # original list is untouched
    with pytest.raises(ValueError):
        sort_cars(cars, "9")


def test_add_car(cars, monkeypatch, temp_data_file):
    # model, color, invalid price, valid price (with comma), "press enter"
    feed_input(monkeypatch, ["Tesla", "White", "abc", "45,000", ""])
    add_car(cars)

    assert cars[-1] == Car(4, "Tesla", "White", 45000)
    assert load_cars(temp_data_file)[-1] == cars[-1]


def test_update_car(cars, monkeypatch, temp_data_file):
    # id, model, color, price, confirm, "press enter"
    feed_input(monkeypatch, ["2", "G63", "Black", "90000", "y", ""])
    update_car(cars)
    assert cars[1] == Car(2, "G63", "Black", 90000)
    assert load_cars(temp_data_file)[1] == cars[1]


def test_update_car_canceled(cars, monkeypatch):
    feed_input(monkeypatch, ["2", "G63", "Black", "90000", "n", ""])
    update_car(cars)
    assert cars[1] == Car(2, "G Class", "Blue", 80000)


def test_remove_car(cars, monkeypatch, temp_data_file):
    # invalid id, "press enter", valid id, confirm, "press enter"
    feed_input(monkeypatch, ["abc", "", "1", "y", ""])
    remove_car(cars)
    assert [c.code for c in cars] == [2, 3]
    assert [c.code for c in load_cars(temp_data_file)] == [2, 3]


def test_remove_car_not_found(cars, monkeypatch):
    feed_input(monkeypatch, ["99", ""])
    remove_car(cars)
    assert len(cars) == 3


# ---------- Car ----------
def test_car_validation():
    with pytest.raises(ValueError):
        Car(0, "BMW", "Black", 100)
    with pytest.raises(ValueError):
        Car(1, "  ", "Black", 100)
    with pytest.raises(ValueError):
        Car(1, "BMW", "", 100)
    with pytest.raises(ValueError):
        Car(1, "BMW", "Black", -5)
    with pytest.raises(ValueError):
        Car(1, "BMW", "Black", "nan")
    assert Car(1, " BMW ", " Black ", "1,500").to_dict() == {
        "id": 1,
        "model": "BMW",
        "color": "Black",
        "price": 1500,
    }


def test_car_dict_round_trip():
    car = Car(7, "Audi", "Silver", 199.5)
    assert Car.from_dict(car.to_dict()) == car
    with pytest.raises(KeyError):
        Car.from_dict({"id": 1})


def test_format_price():
    assert format_price(20000) == "20,000"
    assert format_price(19.5) == "19.50"


# ---------- storage ----------
def test_save_and_load(cars, tmp_path):
    path = tmp_path / "data" / "cars.json"
    save_cars(cars, path)
    assert load_cars(path) == cars
    assert json.loads(path.read_text(encoding="utf-8"))[0]["model"] == "BMW 530i"


def test_load_creates_sample_file_on_first_run(temp_data_file):
    loaded = load_cars()
    assert len(loaded) == 3
    assert temp_data_file.exists()


def test_load_corrupt_file(tmp_path):
    path = tmp_path / "cars.json"
    path.write_text("{ not valid json", encoding="utf-8")
    with pytest.raises(StorageError):
        load_cars(path)
    assert (tmp_path / "cars.json.bak").exists()
    assert not path.exists()


def test_load_duplicate_ids(tmp_path):
    path = tmp_path / "cars.json"
    item = {"id": 1, "model": "A", "color": "B", "price": 1}
    path.write_text(json.dumps([item, item]), encoding="utf-8")
    with pytest.raises(StorageError):
        load_cars(path)


def test_ctrl_d_in_submenu_returns_to_main_menu(cars, monkeypatch):
    from project import menu

    answers = iter(["1", EOFError, "4", EOFError, "0"])

    def fake_input(_=""):
        value = next(answers)
        if value is EOFError:
            raise EOFError
        return value

    monkeypatch.setattr("builtins.input", fake_input)
    menu(cars)  # returns normally via "0" instead of crashing or exiting early
    assert len(cars) == 3
