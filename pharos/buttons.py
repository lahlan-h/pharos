from queue import Empty, Queue
from threading import Thread
from time import sleep

from displayhatmini import DisplayHATMini

BUTTON_NAMES = {
    DisplayHATMini.BUTTON_A: "A",
    DisplayHATMini.BUTTON_B: "B",
    DisplayHATMini.BUTTON_X: "X",
    DisplayHATMini.BUTTON_Y: "Y",
}


class Buttons:
    def __init__(self, hat: DisplayHATMini):
        self.hat = hat
        self.presses = Queue()
        Thread(target=self.watch, daemon=True).start()

    def watch(self) -> None:
        """Run in the background, polls for button presses 50 times a second."""
        was_pressed = {pin: False for pin in BUTTON_NAMES}

        while True:
            for pin, name in BUTTON_NAMES.items():
                is_pressed = self.hat.read_button(pin)
                if is_pressed and not was_pressed[pin]:  # just went down
                    self.presses.put(name)
                was_pressed[pin] = is_pressed
            sleep(0.02)

    def get_press(self) -> str | None:
        """Return the oldest unhandled press ("A", "B", "X", or "Y"), or None."""
        try:
            return self.presses.get_nowait()
        except Empty:
            return None
