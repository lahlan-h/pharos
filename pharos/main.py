import os
from time import sleep

from pharos.display import Display

REQUIRED_SETTINGS = ["RS232"]


def main() -> None:
    display = Display()

    try:
        # retrieve .env file settings and check for missing required settings
        for key in REQUIRED_SETTINGS:
            if os.environ.get(key, "") == "":
                raise ValueError(f"{key} has been assigned to nothing.")

        while True:
            display.draw_operation_screen()
            sleep(0.2)

    except ValueError as error:
        display.draw_error_screen(str(error))
