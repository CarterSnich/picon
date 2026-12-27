from math import ceil
from random import getrandbits
from time import ticks_diff
import os

from sys import modules

from config import SCREEN_HEIGHT, SCREEN_WIDTH


def get_center_x(width: int):
    return (SCREEN_WIDTH - width) // 2


def get_center_y(height: int):
    return (SCREEN_HEIGHT - height) // 2


def get_center(width, height):
    return get_center_x(width), get_center_y(height)


def ms_to_hms(milliseconds: int):
    seconds = milliseconds // 1000
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    return h, m, s


def randbool():
    return bool(getrandbits(1))


def elapsed(current, last):
    return ticks_diff(current, last)


def has_elapsed(current, last, interval):
    return ticks_diff(current, last) >= interval


def has_not_elapsed(current, last, interval):
    return ticks_diff(current, last) < interval


def unload_module(path):
    del modules[path]


def get_percentage(n, of):
    if of == 0:
        raise ValueError("of cannot be zero")
    if n > of:
        raise ValueError(f"n ({n}) cannot be greater than of ({of})")
    return min(100, ceil((n / of) * 100))


def file_exists(path: str):
    try:
        os.stat(path)
        return True
    except OSError:
        return False
