import os
from dataclasses import dataclass
from enum import Enum
from time import sleep, time

from pharos.buttons import Buttons
from pharos.display import Display
from pharos.plc import PLC


class Mode(Enum):
    OPERATION = "operation"
    CONFIGURATION = "configuration"
    ERROR = "error"


@dataclass(frozen=True)
class Settings:
    rs232: str
    hotspot_ssid: str
    hotspot_password: str


@dataclass
class State:
    settings: Settings
    mode: Mode = Mode.OPERATION
    plc_online: bool = False
    plc_checked_at: float = 0.0

    # ADDRESS
    # API_PORT
    # LAST_PROGRAM


def read_setting(key: str) -> str:
    """Return one setting from the environment or raise an error if it is missing."""
    value = os.environ.get(key, "")
    if value == "":
        raise ValueError(f"{key} is missing from the .env file")
    return value


def load_environment() -> Settings:
    """Return the .env settings or raise an error if a required one is missing."""
    return Settings(
        rs232=read_setting("RS232"),
        hotspot_ssid=read_setting("HOTSPOT_SSID"),
        hotspot_password=read_setting("HOTSPOT_PASSWORD"),
    )


def update_state(state: State, plc: PLC) -> None:
    """Refresh the state dataclass"""

    # A dead serial link blocks for the timeout, so only query once a second
    if time.monotonic() - state.plc_checked_at >= 1.0:
        state.plc_online = plc.is_online()
        state.plc_checked_at = time.monotonic()


def setup() -> None:
    """Check if configuration files exist otherwise create them."""
    # initate configuration files
    # /etc/pharos/config.json -> last flash program name, maybe API deeds
    # /etc/pharos/program.st -> store last flashed program here to load coils, discrete regisers, holding registers, input registers into API


def main() -> None:
    display = Display()

    try:
        state = State(settings=load_environment())
        plc = PLC(state.settings.rs232)
        buttons = Buttons(display.display)

        while True:
            button = buttons.get_press()

            match button:
                case "A" | "B":
                    state.mode = Mode.ERROR
                case "X":
                    state.mode = Mode.CONFIGURATION
                case "Y":
                    state.mode = Mode.OPERATION

            update_state(state, plc)

            match state.mode:
                case Mode.OPERATION:
                    display.draw_operation_screen(state)
                case Mode.CONFIGURATION:
                    display.draw_configuration_screen(state)
                case Mode.ERROR:
                    display.draw_error_screen("User triggered an error, please talk to device administrators")

            sleep(0.2)

    except ValueError as error:
        display.draw_error_screen(str(error))
