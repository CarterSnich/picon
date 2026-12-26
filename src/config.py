"""
Hardware pin configuration.
"""

from micropython import const

# ----------------------------------------------------------------------
# Display
# ----------------------------------------------------------------------
SCK = const(18)
SDA = const(19)
CS = const(17)
DC = const(16)
RST = const(20)

SCREEN_WIDTH = const(128)
SCREEN_HEIGHT = const(64)

# ----------------------------------------------------------------------
# Input
# ----------------------------------------------------------------------
KEY_A = const(7)
KEY_B = const(6)
KEY_X = const(4)
KEY_Y = const(5)
KEY_START = const(3)
KEY_SELECT = const(2)

DPAD_ROWS = (8, 9)
DPAD_COLS = (10, 11)

# ----------------------------------------------------------------------
# Peripherals
# ----------------------------------------------------------------------
SPEAKER = const(12)
FLASH = const(13)
