import textwrap
from importlib.metadata import version
from pathlib import Path

from displayhatmini import DisplayHATMini
from PIL import Image, ImageDraw, ImageFont

from pharos.state import State

FONT_PATH = Path(__file__).parent / "fonts" / "VT323-Regular.ttf"

BACKGROUND = "#12151a"
BACKGROUND_ERROR = "#3300ff"
TEXT = "#e8ecf1"
TEXT_MUTED = "#a0a0b4"
PRIMARY = "#abd7e5"
SUCCESS = "#70db5d"
DANGER = "#ff5b5b"
WARNING = "#ffc233"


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
        self.write_text(25, y_axis, subject, TEXT_MUTED, self.text_font)
        self.write_text(95, y_axis, content, colour, self.text_font)

    def draw_status(self, x_axis: int, y_axis: int, subject: str, online: bool) -> None:
        """Draws a coloured dot with '<subject> online' or '<subject> offline' in the top right."""
        colour = SUCCESS if online else DANGER
        word = "online" if online else "offline"

        self.draw.ellipse((x_axis, y_axis + 10, x_axis + 8, y_axis + 18), fill=colour)
        self.draw.text((x_axis + 14, y_axis), f"{subject} {word}", fill=TEXT, font=self.text_font)

    def draw_line(self, y_axis: int) -> None:
        """Draws a muted horizontal line across the screen."""
        self.draw.line((10, y_axis, self.frame.width - 10, y_axis), fill=TEXT_MUTED)

    def write_text(self, x_axis: int, y_axis: int, text: str, colour: str, font: ImageFont.FreeTypeFont) -> None:
        """Draws text that wraps onto new lines"""
        char_width = self.draw.textlength("M", font=self.text_font)
        max_chars = int((self.frame.width - x_axis - 10) // char_width)
        lines = textwrap.wrap(text, width=max_chars)

        self.draw.text((x_axis, y_axis), "\n".join(lines), fill=colour, font=font)

    # screens

    def draw_operation_screen(self, state: State) -> None:
        """Writes operation screen to PIM589 display."""
        self.clear(BACKGROUND)

        self.write_text(10, 15, "PHAROS", TEXT, self.title_font)

        self.draw_status(186, 8, "Rig", state.plc_online)
        self.draw_status(186, 32, "API", True)

        self.draw_line(66)

        if state.hotspot_online:
            self.draw_row(75, "Wi-Fi", state.settings.hotspot_ssid, TEXT)
            self.draw_row(115, "Pass", state.settings.hotspot_password, TEXT)
        else:
            self.draw_row(75, "Wi-Fi", "OFF", DANGER)
            self.draw_row(115, "Pass", "-", TEXT_MUTED)

        if state.hotspot_address != "":
            self.draw_row(155, "API", f"{state.hotspot_address}:{state.settings.port}", PRIMARY)
        else:
            self.draw_row(155, "API", "Unreachable", WARNING)

        self.draw_row(195, "File", "state_test.st", TEXT)

        self.draw_version()
        self.show()

    def draw_configuration_screen(self, state: State) -> None:
        """Writes configuration screen to PIM589 display."""
        self.clear(BACKGROUND)

        self.write_text(10, 15, "SETTINGS", TEXT, self.title_font)

        self.draw_status(186, 8, "Rig", state.plc_online)
        self.draw_status(186, 32, "API", True)

        self.draw_line(66)

        address = ""

        if not state.ethernet_in:
            headline, colour = "Waiting for cable", TEXT
            hint = "Plug into the ethernet port on the PHAROS unit."
        elif state.ethernet_address == "":
            headline, colour = "Cable in, no address", WARNING
            hint = "On a laptop, turn on internet sharing."
        elif not state.internet_online:
            headline, colour = "Cable in, no internet", WARNING
            hint = "Staff sign in at"
            address = f"{state.ethernet_address}:{state.settings.port}"
        else:
            headline, colour = "Cable connected", SUCCESS
            hint = "Staff sign in at"
            address = f"{state.ethernet_address}:{state.settings.port}"

        self.write_text(25, 75, headline, colour, self.text_font)
        self.write_text(25, 120, hint, TEXT_MUTED, self.text_font)
        self.write_text(25, 150, address, PRIMARY, self.text_font)

        self.draw_status(25, 195, "Internet", state.internet_online)

        self.draw_version()
        self.show()

    def draw_error_screen(self, error_description) -> None:
        """Writes error screen to PIM589 display."""
        self.clear(BACKGROUND_ERROR)

        self.write_text(10, 10, "Pharos experienced an error", TEXT, self.text_font)
        self.write_text(40, 40, error_description, TEXT, self.text_font)

        self.show()

    def draw_reboot_screen(self) -> None:
        """Writes reboot screen to PIM589 display."""
        self.clear(BACKGROUND)

        self.write_text(10, 10, "Rebooting...", TEXT, self.text_font)
        self.write_text(
            40, 40, "Keep the unit powered. It will be ready in about a minute. ", TEXT_MUTED, self.text_font
        )

        self.draw_version()
        self.show()
