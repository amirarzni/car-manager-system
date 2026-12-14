from models.car import Car
from src.display import (
    print_inventory,
    print_menu,
    print_sort_menu,
    print_table,
)
from src.storage import StorageError, load_cars, save_cars
from src.utils import MessageType, clear_console, confirm, get_input, print_message

# option -> (title, sort key, reverse)
SORT_OPTIONS = {
    "1": ("Price (Low to High)", lambda car: car.price, False),
    "2": ("Price (High to Low)", lambda car: car.price, True),
    "3": ("ID (Ascending)", lambda car: car.code, False),
}


def next_car_id(cars):
    """Return the next free ID (highest existing ID + 1)."""
    return max((car.code for car in cars), default=0) + 1


def find_car_index(cars, code):
    """Return the index of the car with this ID, or -1 if it does not exist."""
    for index, car in enumerate(cars):
        if car.code == code:
            return index
    return -1


def sort_cars(cars, option):
    """Return a sorted copy of the list. `option` is a key of SORT_OPTIONS."""
    if option not in SORT_OPTIONS:
        raise ValueError(f"Unknown sort option: {option}")
    _, key, reverse = SORT_OPTIONS[option]
    return sorted(cars, key=key, reverse=reverse)


def persist(cars):
    """Save to disk. Returns True on success, False (with a message) on failure."""
    try:
        save_cars(cars)
    except OSError as error:
        print_message(f"Could not save changes to disk: {error}", MessageType.ERROR, True)
        return False
    return True


def prompt_car_id(action):
    while True:
        value = get_input(f"Enter the ID of the car to {action}: ").strip()
        if value.isdecimal():
            return int(value)
        print_message("Invalid ID! Please enter a numeric value.", MessageType.ERROR, True)


def add_car(cars):
    code = next_car_id(cars)
    model = Car.get_car_model()
    color = Car.get_car_color()
    price = Car.get_car_price()

    cars.append(Car(code, model, color, price))
    if persist(cars):
        print_message(f"Car successfully added! (ID: {code})", MessageType.SUCCESS, True)


def update_car(cars):
    code = prompt_car_id("update")
    index = find_car_index(cars, code)
    if index == -1:
        print_message(f"No car found with ID: {code}.", MessageType.WARNING, True)
        return

    print()
    print_table([cars[index]])
    print_message(f"Enter the new information for car (ID: {code}).", MessageType.INFO)

    model = Car.get_car_model()
    color = Car.get_car_color()
    price = Car.get_car_price()

    if confirm("Do you want to save these changes?"):
        cars[index] = Car(code, model, color, price)
        if persist(cars):
            print_message(f"Car (ID: {code}) successfully updated.", MessageType.SUCCESS, True)
    else:
        print_message(f"Update operation for car (ID: {code}) was canceled.", MessageType.WARNING, True)


def remove_car(cars):
    code = prompt_car_id("remove")
    index = find_car_index(cars, code)
    if index == -1:
        print_message(f"No car found with ID: {code}.", MessageType.WARNING, True)
        return

    print()
    print_table([cars[index]])

    if confirm("Are you sure you want to remove this car?"):
        del cars[index]
        if persist(cars):
            print_message(f"Car (ID: {code}) successfully removed.", MessageType.SUCCESS, True)
    else:
        print_message(f"Removal operation for car (ID: {code}) was canceled.", MessageType.WARNING, True)


def display_cars(cars):
    if not cars:
        print_message("No cars available in the system.", MessageType.WARNING, True)
        return

    titles = {number: option[0] for number, option in SORT_OPTIONS.items()}

    while True:
        clear_console()
        print_sort_menu(titles, len(cars))

        option = get_input("Select option: ").strip()
        if option == "0":
            return
        if option not in SORT_OPTIONS:
            print_message(
                "Invalid option! Please select a valid sorting option.",
                MessageType.ERROR,
                True,
            )
            continue

        clear_console()
        print_inventory(sort_cars(cars, option), titles[option])
        get_input("Press Enter to continue...")


ACTIONS = {
    "1": add_car,
    "2": update_car,
    "3": remove_car,
    "4": display_cars,
}


def menu(cars):
    while True:
        print_menu()
        choice = get_input("Select an option: ").strip()

        if choice == "0":
            print_message("Car Management System has been closed.", MessageType.EXIT)
            return

        action = ACTIONS.get(choice)
        if action is None:
            print_message("Invalid option! Please select a valid menu option.", MessageType.ERROR, True)
            continue

        # Ctrl+D inside a sub-menu cancels it and returns to the main menu
        try:
            action(cars)
        except EOFError:
            continue


def main():
    try:
        cars = load_cars()
    except StorageError as error:
        print_message(str(error), MessageType.WARNING, True)
        cars = []

    try:
        menu(cars)
    except (EOFError, KeyboardInterrupt):
        print_message("Car Management System has been closed.", MessageType.EXIT)


if __name__ == "__main__":
    main()
