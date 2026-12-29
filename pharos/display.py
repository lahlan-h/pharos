import textwrap
from importlib.metadata import version
from pathlib import Path

from displayhatmini import DisplayHATMini
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = Path(__file__).parent / "fonts" / "VT323-Regular.ttf"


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

        # display object utilities
        self.frame = Image.new("RGB", (DisplayHATMini.WIDTH, DisplayHATMini.HEIGHT))
        self.draw = ImageDraw.Draw(self.frame)
        self.draw.fontmode = "1"  # no text smoothing
        self.title_font = ImageFont.truetype(FONT_PATH, size=45)
        self.text_font = ImageFont.truetype(FONT_PATH, size=26)
        self.display = DisplayHATMini(self.frame)

    def set_led(self) -> None:
        pass

    def show(self) -> None:
        self.display.st7789.display(self.frame.rotate(180))  # panel is mounted upside down

    def draw_operation_screen(self) -> None:
        self.draw.rectangle((0, 0, self.frame.width, self.frame.height), fill=self.background)

        self.draw.text((10, 10), "PHAROS", fill=self.text, font=self.title_font)
        self.draw.text((260, 220), self.app_version, fill=self.text_muted, font=self.text_font)

        self.show()

    def draw_error_screen(self, error_description) -> None:
        self.draw.rectangle((0, 0, self.frame.width, self.frame.height), fill=self.background_error)

        self.draw.text((10, 10), "PHAROS experienced an error", fill=self.text_font, font=self.text_font)

        lines = textwrap.wrap(f"- {error_description}", width=40)
        self.draw.text((20, 20), "\n".join(lines), fill=self.text_muted, font=self.text_font)

        self.draw.text((260, 220), self.app_version, fill=self.text_muted, font=self.text_font)

        self.show()
