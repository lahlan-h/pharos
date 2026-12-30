import textwrap
from importlib.metadata import version
from pathlib import Path

from displayhatmini import DisplayHATMini
from PIL import Image, ImageDraw, ImageFont

from pharos.plc import PLC

FONT_PATH = Path(__file__).parent / "fonts" / "VT323-Regular.ttf"

BACKGROUND = "#12151a"
BACKGROUD_ERROR = "#3300ff"
TEXT = "#e8ecf1"
TEXT_MUTED = "#a0a0b4"
PRIMARY = "#abd7e5"
SUCCESS = "#70db5d"
DANGER = "#ff5b5b"
WARNING = "#ff7b2e"


class Display:
    def __init__(self):
        self.app_version = f"v{version('pharos')}"

        self.frame = Image.new("RGB", (DisplayHATMini.WIDTH, DisplayHATMini.HEIGHT))
        self.draw = ImageDraw.Draw(self.frame)
        self.draw.fontmode = "1"  # no text smoothing
        self.title_font = ImageFont.truetype(FONT_PATH, size=45)
        self.text_font = ImageFont.truetype(FONT_PATH, size=26)
        self.display = DisplayHATMini(self.frame)

    # drawing helpers

    def clear(self, colour: str) -> None:
        self.draw.rectangle((0, 0, self.frame.width, self.frame.height), fill=colour)

    def draw_version(self) -> None:
        self.draw.text((253, 215), self.app_version, fill=TEXT_MUTED, font=self.text_font)

    def show(self) -> None:
        self.display.st7789.display(self.frame.rotate(180))  # panel is mounted upside down

    # screens

    def draw_operation_screen(self, plc: PLC, button: str | None) -> None:
        """Writes operation screen to PIM589 display"""
        self.clear(BACKGROUND)

        self.draw.text((10, 10), "PHAROS", fill=TEXT, font=self.title_font)

        if button is None:
            self.draw.text((50, 50), "No press", fill=TEXT_MUTED, font=self.text_font)
        else:
            self.draw.text((50, 50), button, fill=TEXT, font=self.text_font)

        self.draw_version()
        self.show()

    def draw_error_screen(self, error_description) -> None:
        """Writes error screen to PIM589 display"""
        self.clear(BACKGROUD_ERROR)

        self.draw.text((10, 10), "PHAROS experienced an error", fill=TEXT, font=self.text_font)
        lines = textwrap.wrap(f"- {error_description}", width=40)
        self.draw.text((20, 20), "\n".join(lines), fill=TEXT_MUTED, font=self.text_font)

        self.draw_version()
        self.show()
