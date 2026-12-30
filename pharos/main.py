import os
from dataclasses import dataclass
from enum import Enum
from time import sleep

from pharos.display import Display
from pharos.plc import PLC
from pharos.buttons import Buttons


class Mode(Enum):
    OPERATION = "operation"
    CONFIGURATION = "configuration"


@dataclass
class State:
    mode: Mode = Mode.OPERATION
    plc_online: bool = False
    api_online: bool = False


REQUIRED_SETTINGS = ["RS232"]


def check_environment() -> None:
    # Raise ValueError if a required setting is missing or empty.
    for key in REQUIRED_SETTINGS:
        if os.environ.get(key, "") == "":
            raise ValueError(f"{key} has been assigned to nothing.")


def poll_state(state: State) -> None:
    pass


def main() -> None:
    display = Display()

    try:
        check_environment()
        plc = PLC(os.environ["RS232"])
        buttons = Buttons(display.display)
        state = State()

        last_button = None

        while True:
            button = buttons.get_press()

            if button is not None:
                last_button = button

            if button == "A":
                display.draw_error_screen("User triggered error screen.")
            else:
                display.draw_operation_screen(plc, last_button)

            sleep(0.2)

    except ValueError as error:
        display.draw_error_screen(str(error))
