import os
from dataclasses import dataclass
from enum import Enum
from time import sleep

from pharos.buttons import Buttons
from pharos.display import Display
from pharos.plc import PLC


class Mode(Enum):
    OPERATION = "operation"
    CONFIGURATION = "configuration"
    ERROR = "error"


@dataclass
class State:
    mode: Mode = Mode.OPERATION
    plc_online: bool = False


REQUIRED_SETTINGS = ["RS232"]


def check_environment() -> None:
    """Raise ValueError if a required setting is missing or empty."""
    for key in REQUIRED_SETTINGS:
        if os.environ.get(key, "") == "":
            raise ValueError(f"{key} has been assigned to nothing.")


def update_state(state: State, plc: PLC) -> None:
    """Refresh the state dataclass"""
    state.plc_online = plc.is_online()


def main() -> None:
    display = Display()

    try:
        check_environment()
        plc = PLC(os.environ["RS232"])
        buttons = Buttons(display.display)
        state = State()

        while True:
            button = buttons.get_press()

            match button:
                case "A" | "B":
                    state.mode = Mode.ERROR
                case "X":
                    state.mode = Mode.CONFIGURATION
                case "Y":
                    state.mode = Mode.OPERATION

            # Update state object later with update_state()

            match state.mode:
                case Mode.OPERATION:
                    display.draw_operation_screen()
                case Mode.CONFIGURATION:
                    display.draw_configuration_screen()
                case Mode.ERROR:
                    display.draw_error_screen("User triggered an error, please talk to device administrators")

            sleep(0.2)

    except ValueError as error:
        display.draw_error_screen(str(error))
