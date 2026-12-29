from displayhatmini import DisplayHATMini
from itertools import cycle
from PIL import Image, ImageDraw, ImageFont
from time import sleep
from importlib.metadata import version

def main() -> None:
    frame = Image.new("RGB", (DisplayHATMini.WIDTH, DisplayHATMini.HEIGHT))
    draw = ImageDraw.Draw(frame)
    display = DisplayHATMini(frame)
    font = ImageFont.load_default(size=24)
    app_version = f"v{version('pharos')}"

    screens = [
        ("pharos online", "red", (0.2, 0.0, 0.0)),
        ("screen two", "green", (0.0, 0.2, 0.0)),
        ("screen three", "blue", (0.0, 0.0, 0.2)),
    ]

    for text, colour, led in cycle(screens):
        draw.rectangle((0, 0, frame.width, frame.height), fill=colour)  # also wipes the last screen
        draw.text((10, 10), text, fill="white", font=font)
        draw.text((frame.width - 10, frame.height - 10), app_version, fill="white", font=font, anchor="rd")
        display.st7789.display(frame.rotate(180))  # panel is mounted upside down
        display.set_led(*led)
        sleep(5)