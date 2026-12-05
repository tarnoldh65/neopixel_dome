import time
import random
from neopixel import Neopixel

# number of pixels
numpix = 61
# Rings led count starting from outside
ring1 = 24
ring2 = 16
ring3 = 12
ring4 = 8
ring5 = 1

pixels = Neopixel(numpix, 0, 6, "GRB")

pixels.brightness(100)
pixel_index = 0
color_index = 0

def rings_up_rnd_clr():
    r = random.randint(0, 255)
    b = random.randint(0,255)
    g = random.randint(0,255)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(0,numpix-ring2-ring3-ring4-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(ring1,numpix-ring3-ring4-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(ring1+ring2,numpix-ring4-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(ring1+ring2+ring3,numpix-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel(numpix-1, (g, r, b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.show()
    return()

def rings_down_rnd_clr():
    r = random.randint(0, 255)
    b = random.randint(0,255)
    g = random.randint(0,255)
    pixels.fill((0,0,0))
    pixels.set_pixel(numpix-1, (g, r, b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(ring1+ring2+ring3,numpix-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(ring1+ring2,numpix-ring4-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(ring1,numpix-ring3-ring4-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.set_pixel_line(0,numpix-ring2-ring3-ring4-ring5-1,(g,r,b))
    pixels.show()
    time.sleep(0.5)
    pixels.fill((0,0,0))
    pixels.show()
    return()
    
def rand_pixel_color_snake_up():
    for pixel_index in range(numpix):
        r = random.randint(0, 255)
        b = random.randint(0,255)
        g = random.randint(0,255)
        pixels.set_pixel(pixel_index, (g, r, b))
        pixels.show()
        time.sleep(0.1)
    return()

def rand_pixel_color_snake_down():
    for pixel_index in range(numpix-1, -1, -1):
        r = random.randint(0, 255)
        b = random.randint(0,255)
        g = random.randint(0,255)
        pixels.set_pixel(pixel_index, (g, r, b))
        pixels.show()
        time.sleep(0.1)
    return()

def snake_bottom_up():
    r = random.randint(0, 255)
    b = random.randint(0,255)
    g = random.randint(0,255)
    
    for pixel_index in range(numpix):
        pixels.set_pixel(pixel_index, (g, r, b))
        pixels.show()
        time.sleep(0.1)
    return()

def snake_top_down():
    r = random.randint(0, 255)
    b = random.randint(0,255)
    g = random.randint(0,255)
    
    for pixel_index in range(numpix-1, -1, -1):
        pixels.set_pixel(pixel_index, (g, r, b))
        pixels.show()
        time.sleep(0.1)
    return()

def basic_colors_fill():
    colors = [
        (0x00, 0x00, 0xff),
        (0x00, 0xff, 0x00),
        (0xff, 0x00, 0x00),
        (0xff, 0xff, 0x00),
        (0x00, 0xff, 0xff),
        (0xff, 0x00, 0xff),
        (0xff, 0xff, 0xff),
        (0x00, 0x00, 0x00)
    ]
    for color in colors:
        pixels.fill(color)
        pixels.show()
        time.sleep(0.5)
    return()

while True:
    #rings_down_rnd_clr()
    functions = (basic_colors_fill, snake_bottom_up, rand_pixel_color_snake_down, snake_top_down, rand_pixel_color_snake_up,rings_up_rnd_clr, rings_down_rnd_clr)
    random.choice(functions)()
  
  

