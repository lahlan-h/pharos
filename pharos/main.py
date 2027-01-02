import os
from threading import Thread
from time import monotonic, sleep

from pharos.buttons import Buttons
from pharos.display import Display
from pharos.network import (
    get_ethernet_address,
    get_hotspot_address,
    is_cable_connected,
    start_hotspot,
    stop_hotspot,
    watch_internet,
)
from pharos.plc import PLC
from pharos.state import Mode, Settings, State
from pharos.system import reboot_pi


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
        port=read_setting("PORT"),
    )


def update_state(state: State, plc: PLC) -> None:
    """Refresh the state dataclass"""
    state.ethernet_in = is_cable_connected()
    state.ethernet_address = get_ethernet_address()
    state.hotspot_address = get_hotspot_address()
    state.hotspot_online = state.hotspot_address != ""

    # A dead serial link blocks for the timeout, so only query once a second
    if monotonic() - state.plc_checked_at >= 1.0:
        state.plc_online = plc.is_online()
        state.plc_checked_at = monotonic()


def setup() -> None:
    """Check if configuration files exist otherwise create them."""
    # initate configuration files
    # /etc/pharos/config.json -> last flash program name, maybe API deeds
    # /etc/pharos/program.st -> store last flashed program here to load coils, discrete regisers, holding registers, input registers into API
    # initiate hotspot


def main() -> None:
    display = Display()

    try:
        state = State(settings=load_environment())
        plc = PLC(state.settings.rs232)
        buttons = Buttons(display.display)
        Thread(target=watch_internet, args=(state,), daemon=True).start()

        while True:
            button = buttons.get_press()

            match button:
                case "A":
                    display.draw_reboot_screen()
                    reboot_pi()
                    while True:
                        sleep(1)
                case "B":
                    if state.hotspot_address == "":
                        Thread(
                            target=start_hotspot,
                            args=(state.settings.hotspot_ssid, state.settings.hotspot_password),
                            daemon=True,
                        ).start()
                    else:
                        Thread(target=stop_hotspot, daemon=True).start()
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
        # hold the error on screen, exiting would make Docker restart the container
        while True:
            sleep(1)
    except Exception as error:  # noqa: BLE001 - last resort, show any crash on the display
        display.draw_error_screen(str(error))
        # hold the error on screen, exiting would make Docker restart the container
        while True:
            sleep(1)
