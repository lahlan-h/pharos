import textwrap
from importlib.metadata import version
from pathlib import Path
from queue import Empty, Queue
from threading import Thread
from time import sleep

from displayhatmini import DisplayHATMini
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = Path(__file__).parent / "fonts" / "VT323-Regular.ttf"

BUTTON_NAMES = {
    DisplayHATMini.BUTTON_A: "A",  # pin 5
    DisplayHATMini.BUTTON_B: "B",  # pin 6
    DisplayHATMini.BUTTON_X: "X",  # pin 16
    DisplayHATMini.BUTTON_Y: "Y",  # pin 24
}


class Display:
    def __init__(self):
        # static device information
        self.app_version = f"v{version('pharos')}"

        # styling
        self.background = "#12151a"
        self.background_error = "#3300ff"
        self.text = "#e8ecf1"
        self.text_muted = "#a0a0b4"
        self.primary = "#abd7e5"
        self.success = "#70db5d"
        self.danger = "#ff5b5b"
        self.warning = "#ff7b2e"

        # display implementation
        self.frame = Image.new("RGB", (DisplayHATMini.WIDTH, DisplayHATMini.HEIGHT))
        self.draw = ImageDraw.Draw(self.frame)
        self.draw.fontmode = "1"  # no text smoothing
        self.title_font = ImageFont.truetype(FONT_PATH, size=45)
        self.text_font = ImageFont.truetype(FONT_PATH, size=26)
        self.display = DisplayHATMini(self.frame)

        # button and LED implementation
        self.button_presses = Queue()
        Thread(target=self.watch_buttons, daemon=True).start()
        self.led_colour = "#FFFFFF"

    def show_led(self) -> None:
        self.display.set_led(self.led_colour)

    def show(self) -> None:
        self.display.st7789.display(self.frame.rotate(180))  # panel is mounted upside down

    # runs in the background, checking the buttons 50 times a second
    def watch_buttons(self) -> None:
        was_pressed = {pin: False for pin in BUTTON_NAMES}

        while True:
            for pin, name in BUTTON_NAMES.items():
                is_pressed = self.display.read_button(pin)
                if is_pressed and not was_pressed[pin]:  # just went down
                    self.button_presses.put(name)
                was_pressed[pin] = is_pressed
            sleep(0.02)

    # returns "A", "B", "C", "D" or None
    def get_button_press(self) -> str | None:
        try:
            return self.button_presses.get_nowait()
        except Empty:
            return None

    def draw_operation_screen(self, button: str | None) -> None:
        self.draw.rectangle((0, 0, self.frame.width, self.frame.height), fill=self.background)

        self.draw.text((10, 10), "PHAROS", fill=self.text, font=self.title_font)

        if button == None:
            self.draw.text((50, 50), "No press", fill=self.text_muted, font=self.text_font)
        else:
            self.draw.text((50, 50), button, fill=self.text, font=self.text_font)

        self.draw.text((248, 215), self.app_version, fill=self.text_muted, font=self.text_font)

        self.show()

    def draw_error_screen(self, error_description) -> None:
        self.draw.rectangle((0, 0, self.frame.width, self.frame.height), fill=self.background_error)

        self.draw.text((10, 10), "PHAROS experienced an error", fill=self.text_font, font=self.text_font)

        lines = textwrap.wrap(f"- {error_description}", width=40)
        self.draw.text((20, 20), "\n".join(lines), fill=self.text_muted, font=self.text_font)

        self.draw.text((248, 215), self.app_version, fill=self.text_muted, font=self.text_font)

        self.show()
