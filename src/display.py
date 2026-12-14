import include.config as cfg
import src.utils as util
from src.utils import clear_console


def print_menu(sp=cfg.SPACE):
    clear_console()

    print(f"""{util.GOLD}
{sp} ██████╗ █████╗ ██████╗
{sp}██╔════╝██╔══██╗██╔══██╗
{sp}██║     ███████║██████╔╝
{sp}██║     ██╔══██║██╔══██╗
{sp}╚██████╗██║  ██║██║  ██║
{sp} ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝{util.RESET}

{util.BRIGHT}{util.WHITE}{sp}     MANAGER SYSTEM{util.RESET}
""")

    line = f"{util.GRAY}{'─' * (24 + 2 * len(sp))}{util.RESET}"
    print(line, "\n")

    options = [
        ("1", "Add New Car"),
        ("2", "Update Car Information"),
        ("3", "Remove Car"),
        ("4", "Display Car List"),
        ("0", "Exit"),
    ]

    for number, title in options:
        print(
            f"{sp}{util.GRAY}[{util.GOLD}{number}{util.GRAY}] "
            f"{util.WHITE}{title}{util.RESET}"
        )

    print(f"\n{line}\n")


def print_header(title):
    print(f"\n{util.BRIGHT}{util.WHITE}{cfg.SPACE}{title}{util.RESET}")
    print(f"{util.GRAY}{'─' * cfg.LINE_WIDTH}{util.RESET}\n")


def format_price(price):
    price = float(price)
    return f"{price:,.0f}" if price.is_integer() else f"{price:,.2f}"


def _fit(text, width):
    """Shorten text so it never breaks the table alignment."""
    return text if len(text) <= width else text[: width - 3] + "..."


def format_row(car):
    return (
        f"{cfg.SPACE}"
        f"{car.code:^5}|"
        f"{_fit(car.model, 25):^25}|"
        f"{_fit(car.color, 20):^20}|"
        f"{format_price(car.price):^15}"
    )


def print_table(cars):
    print(f'{cfg.SPACE}{"ID":^5}|{"Model":^25}|{"Color":^20}|{"Price":^15}')
    print(cfg.SPACE, "-" * cfg.TABLE_WIDTH, sep="")
    for car in cars:
        print(format_row(car))


def print_sort_menu(titles, total):
    """titles: dict like {"1": "Price (Low to High)", ...}"""
    print_header("CAR INVENTORY")
    print(f"{cfg.SPACE}{util.CYAN}Total Cars: {total}{util.RESET}\n")
    print(f"{cfg.SPACE}{util.WHITE}Sort By:{util.RESET}")

    for number, title in titles.items():
        print(
            f"{cfg.SPACE}{util.GRAY}[{util.GOLD}{number}{util.GRAY}] "
            f"{util.WHITE}{title}{util.RESET}"
        )

    print(
        f"{cfg.SPACE}{util.GRAY}[{util.GOLD}0{util.GRAY}] "
        f"{util.WHITE}Back to Main Menu{util.RESET}\n"
    )


def print_inventory(cars, sort_title):
    print_header("CAR INVENTORY")
    print(
        f"{cfg.SPACE}{util.CYAN}"
        f"Total: {len(cars)} car(s) | Sorted by: {sort_title}{util.RESET}\n"
    )
    print_table(cars)
    print(f"\n{util.GRAY}{'─' * cfg.LINE_WIDTH}{util.RESET}")
