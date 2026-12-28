from displayhatmini import DisplayHATMini
from itertools import cycle
from PIL import Image, ImageDraw, ImageFont
from time import sleep


def main() -> None:
    frame = Image.new("RGB", (DisplayHATMini.WIDTH, DisplayHATMini.HEIGHT))
    draw = ImageDraw.Draw(frame)
    display = DisplayHATMini(frame)
    font = ImageFont.load_default(size=24)

    screens = [("pharos online", "red"), ("screen two", "green"), ("screen three", "blue")]

    for text, colour in cycle(screens):
        draw.rectangle((0, 0, frame.width, frame.height), fill=colour)  # also wipes the last screen
        draw.text((10, 10), text, fill="white", font=font)
        display.display()
        sleep(5)