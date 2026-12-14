import os
from enum import Enum

from colorama import Fore, Style, just_fix_windows_console

import include.config as cfg

just_fix_windows_console()

RED = Fore.RED
GREEN = Fore.GREEN
YELLOW = Fore.YELLOW
CYAN = Fore.CYAN
BLUE = Fore.BLUE
MAGENTA = Fore.MAGENTA
WHITE = Fore.WHITE
LIGHT_CYAN = Fore.LIGHTCYAN_EX
LIGHT_BLUE = Fore.LIGHTBLUE_EX
BRIGHT = Style.BRIGHT
GOLD = Fore.LIGHTYELLOW_EX
SILVER = Fore.LIGHTWHITE_EX
GRAY = Fore.LIGHTBLACK_EX
RESET = Style.RESET_ALL


class MessageType(Enum):
    INPUT = (">", CYAN)
    ERROR = ("!", RED)
    SUCCESS = ("#", GREEN)
    WARNING = ("*", YELLOW)
    INFO = ("i", BLUE)
    EXIT = ("x", MAGENTA)
    PAUSE = ("~", WHITE)


def print_message(message, message_type, pause=False):
    symbol, color = message_type.value

    print(f"\n{cfg.SPACE}{color}[{symbol}]{WHITE} {message}{RESET}")

    if pause:
        input(
            f"\n{cfg.SPACE}{MessageType.PAUSE.value[1]}"
            f"[~] Press Enter to continue...{RESET}"
        )


def get_input(message, message_type=MessageType.INPUT):
    symbol, color = message_type.value

    return input(f"\n{cfg.SPACE}{color}[{symbol}]{WHITE} {message}{RESET}")


def confirm(message):
    """Ask a yes/no question. Only 'y' / 'yes' counts as yes."""
    answer = get_input(f"{message} (y/N): ")
    return answer.strip().lower() in ("y", "yes")


def clear_console():
    os.system("cls" if os.name == "nt" else "clear")
