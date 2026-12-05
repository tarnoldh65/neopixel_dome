import time
import random
from micropython import const
from neopixel import Neopixel

NUMPIX = const(61)
RING_SIZES = (24, 16, 12, 8, 1)  # LED count per ring, outside -> center

pixels = Neopixel(NUMPIX, 0, 6, "GRB")
pixels.brightness(150)

OFF = (0, 0, 0)

# Precompute (start, end) index pairs for each ring once (end is inclusive)
_rings = []
_start = 0
for _size in RING_SIZES:
    _rings.append((_start, _start + _size - 1))
    _start += _size
RINGS_UP = tuple(_rings)          # outside -> center
RINGS_DOWN = tuple(reversed(RINGS_UP))  # center -> outside
del _rings, _start, _size

PIXELS_UP = range(NUMPIX)
PIXELS_DOWN = range(NUMPIX - 1, -1, -1)

BASIC_COLORS = (
    (0x00, 0x00, 0xff),
    (0x00, 0xff, 0x00),
    (0xff, 0x00, 0x00),
    (0xff, 0xff, 0x00),
    (0x00, 0xff, 0xff),
    (0xff, 0x00, 0xff),
    (0xff, 0xff, 0xff),
    OFF,
)

_getrandbits = random.getrandbits
_sleep_ms = time.sleep_ms


def rand_color():
    # One 24-bit random call instead of three randint() calls
    c = _getrandbits(24)
    return (c >> 16, (c >> 8) & 0xFF, c & 0xFF)


def show_rings(order, delay_ms=500):
    color = rand_color()
    for start, end in order:
        pixels.fill(OFF)
        pixels.set_pixel_line(start, end, color)
        pixels.show()
        _sleep_ms(delay_ms)
    pixels.fill(OFF)
    pixels.show()


def snake(indices, random_each=False, delay_ms=100):
    color = rand_color()
    for i in indices:
        if random_each:
            color = rand_color()
        pixels.set_pixel(i, color)
        pixels.show()
        _sleep_ms(delay_ms)


def basic_colors_fill(delay_ms=500):
    for color in BASIC_COLORS:
        pixels.fill(color)
        pixels.show()
        _sleep_ms(delay_ms)


# Built once, not on every loop iteration
ANIMATIONS = (
    basic_colors_fill,
    lambda: snake(PIXELS_UP),                     # snake_bottom_up
    lambda: snake(PIXELS_DOWN),                   # snake_top_down
    lambda: snake(PIXELS_UP, random_each=True),   # rand_pixel_color_snake_up
    lambda: snake(PIXELS_DOWN, random_each=True), # rand_pixel_color_snake_down
    lambda: show_rings(RINGS_UP),                 # rings_up_rnd_clr
    lambda: show_rings(RINGS_DOWN),               # rings_down_rnd_clr
)

while True:
    random.choice(ANIMATIONS)()