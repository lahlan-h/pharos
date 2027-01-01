import textwrap
from importlib.metadata import version
from pathlib import Path

from displayhatmini import DisplayHATMini
from PIL import Image, ImageDraw, ImageFont

from pharos.state import State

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
        """Clears the screen and sets it to the provided colour."""
        self.draw.rectangle((0, 0, self.frame.width, self.frame.height), fill=colour)

    def draw_version(self) -> None:
        """Draws the version of the PHAROS software in the bottom right corner."""
        self.draw.text((253, 215), self.app_version, fill=TEXT_MUTED, font=self.text_font)

    def show(self) -> None:
        """Writes the frame to the screen."""
        self.display.st7789.display(self.frame.rotate(180))  # panel is mounted upside down

    def draw_row(self, y_axis: int, subject: str, content: str, colour: str) -> None:
        """Draws a muted subject with its content in a fixed column beside it."""
        self.draw.text((25, y_axis), subject, fill=TEXT_MUTED, font=self.text_font)
        self.draw.text((95, y_axis), content, fill=colour, font=self.text_font)

    def draw_status(self, x_axis: int, y_axis: int, subject: str, online: bool) -> None:
        """Draws a coloured dot with '<subject> online' or '<subject> offline' in the top right."""
        colour = SUCCESS if online else DANGER
        word = "online" if online else "offline"

        self.draw.ellipse((x_axis, y_axis + 10, x_axis + 8, y_axis + 18), fill=colour)
        self.draw.text((x_axis + 14, y_axis), f"{subject} {word}", fill=TEXT, font=self.text_font)

    def draw_line(self, y_axis: int) -> None:
        """Draws a muted horizontal line across the screen."""
        self.draw.line((10, y_axis, self.frame.width - 10, y_axis), fill=TEXT_MUTED)

    # screens

    def draw_operation_screen(self, state: State) -> None:
        """Writes operation screen to PIM589 display"""
        self.clear(BACKGROUND)

        self.draw.text((10, 15), "PHAROS", fill=TEXT, font=self.title_font)

        self.draw_status(186, 8, "Rig", state.plc_online)
        self.draw_status(186, 32, "API", True)

        self.draw_line(66)

        self.draw_row(75, "Wi-Fi", state.settings.hotspot_ssid, TEXT)
        self.draw_row(115, "Pass", state.settings.hotspot_password, TEXT)
        self.draw_row(155, "API", "10.42.0.1:8000", PRIMARY)
        self.draw_row(195, "File", "state_test.st", TEXT)

        self.draw_version()
        self.show()

    def draw_configuration_screen(self, state: State) -> None:
        """Writes configuration screen to PIM589 display"""
        self.clear(BACKGROUND)

        self.draw.text((10, 15), "SETTINGS", fill=TEXT, font=self.title_font)

        self.draw_status(186, 8, "Rig", state.plc_online)
        self.draw_status(186, 32, "API", True)

        # Cable message goes here ...

        self.draw_version()
        self.show()

    def draw_error_screen(self, error_description) -> None:
        """Writes error screen to PIM589 display"""
        self.clear(BACKGROUD_ERROR)

        margin = 10
        char_width = self.draw.textlength("M", font=self.text_font)
        max_chars = int((self.frame.width - 2 * margin) // char_width)
        lines = textwrap.wrap(error_description, width=max_chars, initial_indent="- ", subsequent_indent="  ")

        self.draw.text((10, 10), "PHAROS experienced an error", fill=TEXT, font=self.text_font)
        self.draw.text((margin, 40), "\n".join(lines), fill=TEXT, font=self.text_font)

        self.draw_version()
        self.show()
