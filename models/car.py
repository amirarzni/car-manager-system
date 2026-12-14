import math

from src.utils import MessageType, get_input, print_message


def _to_float(value):
    """Convert a value to float; accepts thousands separators like '20,000'."""
    if isinstance(value, str):
        value = value.replace(",", "").strip()
    return float(value)


class Car:
    def __init__(self, code: int, model: str, color: str, price: float):
        self.code = code
        self.model = model
        self.color = color
        self.price = price

    # ---------- validators ----------
    @staticmethod
    def code_validator(value):
        try:
            value = int(value)
        except (ValueError, TypeError):
            return (False, "Car ID must be a positive integer")
        if value <= 0:
            return (False, "Car ID must be a positive number")
        return (True, "OK")

    @staticmethod
    def model_validator(value):
        if not isinstance(value, str) or not value.strip():
            return (False, "Car Model cannot be empty")
        return (True, "OK")

    @staticmethod
    def color_validator(value):
        if not isinstance(value, str) or not value.strip():
            return (False, "Car Color cannot be empty")
        return (True, "OK")

    @staticmethod
    def price_validator(value):
        try:
            value = _to_float(value)
        except (ValueError, TypeError):
            return (False, "Car Price must be a number")
        if not math.isfinite(value) or value <= 0:
            return (False, "Car Price must be a positive number")
        return (True, "OK")

    # ---------- properties ----------
    @property
    def code(self):
        return self._code

    @code.setter
    def code(self, value):
        valid, msg = Car.code_validator(value)
        if not valid:
            raise ValueError(msg)
        self._code = int(value)

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        valid, msg = Car.model_validator(value)
        if not valid:
            raise ValueError(msg)
        self._model = value.strip()

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        valid, msg = Car.color_validator(value)
        if not valid:
            raise ValueError(msg)
        self._color = value.strip()

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        valid, msg = Car.price_validator(value)
        if not valid:
            raise ValueError(msg)
        self._price = _to_float(value)

    # ---------- JSON conversion ----------
    def to_dict(self) -> dict:
        price = int(self.price) if self.price.is_integer() else self.price
        return {
            "id": self.code,
            "model": self.model,
            "color": self.color,
            "price": price,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Car":
        """Build a Car from a dict. Raises KeyError / TypeError / ValueError on bad data."""
        return cls(data["id"], data["model"], data["color"], data["price"])

    def __eq__(self, other):
        return isinstance(other, Car) and self.to_dict() == other.to_dict()

    def __repr__(self):
        return f"Car({self.code}, {self.model!r}, {self.color!r}, {self.price})"

    # ---------- interactive input ----------
    @staticmethod
    def get_car_model() -> str:
        while True:
            model = get_input(f'{"Model":<10}: ')
            valid, msg = Car.model_validator(model)
            if valid:
                return model.strip()
            print_message(msg, MessageType.ERROR)

    @staticmethod
    def get_car_color() -> str:
        while True:
            color = get_input(f'{"Color":<10}: ')
            valid, msg = Car.color_validator(color)
            if valid:
                return color.strip()
            print_message(msg, MessageType.ERROR)

    @staticmethod
    def get_car_price() -> float:
        while True:
            price = get_input(f'{"Price":<10}: ')
            valid, msg = Car.price_validator(price)
            if valid:
                return _to_float(price)
            print_message(msg, MessageType.ERROR)
