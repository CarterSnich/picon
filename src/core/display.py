from machine import Pin, SPI

import config
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from lib.ssd1309 import SSD1309_SPI

DEFAULT_BRIGHTNESS_LEVEL = 4


class Display(SSD1309_SPI):
    brightness_level: int = 4


    def __init__(self):
        # Initialize SPI with miso=None to avoid GPIO 16 conflict
        spi = SPI(0,
                  baudrate=10_000_000,
                  polarity=0,
                  phase=0,
                  sck=Pin(config.SCK),
                  mosi=Pin(config.SDA),
                  miso=None)  # CRITICAL: Avoid GPIO 16 conflict

        # Initialize display
        super().__init__(SCREEN_WIDTH,
                         SCREEN_HEIGHT,
                         spi,
                         dc=Pin(config.DC),
                         rst=Pin(config.RST),
                         cs=Pin(config.CS))


    def center_text(self, text, offset_x=0, offset_y=0, banner=False, invert=False):
        x = (SCREEN_WIDTH - len(text) * 8) // 2 + offset_x
        y = SCREEN_HEIGHT // 2 - 4 + offset_y

        if banner:
            self.fill_rect(0, y - 1, SCREEN_WIDTH, 9, not invert)
        self.text(text, x, y, banner == invert)
        return x, y


    def right_text(self, text, y=0, offset_x=0, color=1):
        x = (SCREEN_WIDTH + len(text) * 8) + offset_x
        self.text(text, x, y, color)
        return x, y


    def left_text(self, text, y=0, offset_x=0, color=1):
        x = (SCREEN_WIDTH - len(text) * 8) + offset_x
        self.text(text, x, y, color)
        return x, y


    def set_brightness(self, level):
        self.brightness_level = level
        self.contrast(self.brightness_level * 255 // 10)


    def text_wrap(self, text, x=0, y=0, gap=0):
        max_chars = (SCREEN_WIDTH - x) // 8
        lines = []

        for paragraph in str(text).split("\n"):
            line = ""
            for word in paragraph.split():
                if line and len(line) + 1 + len(word) <= max_chars:
                    line += " " + word
                    continue
                if line:
                    lines.append(line)
                while len(word) > max_chars:
                    lines.append(word[:max_chars])
                    word = word[max_chars:]
                line = word
            lines.append(line)

        for line in lines:
            self.text(line, x, y)
            y += 8 + gap

        return y
