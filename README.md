# Neopixel LED Dome Light

![Working neopixel dome](pics/PXL_20261206_041230613.jpg)

A 3.5" half-dome light built on a Raspberry Pi Pico 2 and a 61-LED circular array. Each LED sits in its own channel inside a 3D-printed dome, and each channel is capped with a clear printed lens. The firmware runs 7 lighting effects.

## Wiring

The LED array and the USB-C connector are both wired directly to the Pico.

```
                               Raspberry Pi Pico (Bottom View)
                           _______________________________________
                          |                 [ USB ]               |
                     VBUS | [ ] 40                          1 [ ] | GP0
 LED Array +5V<------VSYS | [ ] 39                          2 [ ] | GP1
                      GND | [ ] 38      (TP1) GND           3 [ ] | GND --------->LED Array Ground
                   3V3_EN | [ ] 37      (TP2) USB D-        4 [ ] | GP2
                     3.3V | [ ] 36      (TP3) USB D+        5 [ ] | GP3
                   ADC_VR | [ ] 35                          6 [ ] | GP4
                     AGND | [ ] 34                          7 [ ] | GP5
                     GP28 | [ ] 33                          8 [ ] | GND
                      GND | [ ] 32      (TP4) GP23          9 [ ] | GP6--------->LED Array Din
                     GP27 | [ ] 31      (TP5) GP25         10 [ ] | GP7
                     GP26 | [ ] 30      (TP6) BOOTSEL      11 [ ] | GP8
                      RUN | [ ] 29                         12 [ ] | GP9
                     GP22 | [ ] 28                         13 [ ] | GND
                      GND | [ ] 27                         14 [ ] | GP10
                     GP21 | [ ] 26                         15 [ ] | GP11
                     GP20 | [ ] 25                         16 [ ] | GP12
                     GP19 | [ ] 24                         17 [ ] | GP13
                      GND | [ ] 23                         18 [ ] | GND
                     GP18 | [ ] 22                         19 [ ] | GP14
                     GP17 | [ ] 21    [ SWCLK GND SWDIO ]  20 [ ] | GP15
                          |_______________________________________|
                            |    |     |     |
                            |    |     |     +----> (TP3) USB D+  [Data +]-----Green Wire-----|
                            |    |     +----------> (TP2) USB D-  [Data -]-----White Wire-----| USB Connector
                            |    +----------------> (TP1) GND     [Ground]-----Black Wire-----|
                            +---------------------> (Pin 40) VBUS [5V Power]---Red Wire-------|
```

### Connection summary

| From | To (Pico) |
|---|---|
| LED array 5V | VSYS (pin 39) |
| LED array GND | GND (pin 3) |
| LED array Din | GP6 (pin 9) |
| USB-C 5V (red) | VBUS (pin 40) |
| USB-C GND (black) | TP1 |
| USB-C D− (white) | TP2 |
| USB-C D+ (green) | TP3 |

## Parts list

| Part | Link |
|---|---|
| Raspberry Pi Pico 2 | [SparkFun](https://www.sparkfun.com/raspberry-pi-pico-2.html) |
| USB-C connector | [Amazon](https://www.amazon.com/dp/B0D1MW6YPL) |
| Push button (not connected yet) | [Amazon](https://www.amazon.com/dp/B0FM8QKSM1) |
| 61-LED circular array | [Amazon](https://www.amazon.com/dp/B0D8J2DW96) |
| PETG filament, black and clear | — |

## 3D-printed parts

| File | Description | Qty | Filament |
|---|---|---|---|
| `LED_dome_61.stl` | 3.5" half dome with 61 light channels | 1 | Black PETG |
| `lens_A_center.stl` | Center lens, 16.8 mm round | 1 | Clear PETG |
| `lens_B_ring8.stl` | Ring 8 lens, 11.9 × 12.0 mm | 8 | Clear PETG |
| `lens_C_ring12.stl` | Ring 12 lens, 11.9 × 12.0 mm | 12 | Clear PETG |
| `lens_D_ring16.stl` | Ring 16 lens, 12.4 × 12.8 mm | 16 | Clear PETG |
| `lens_E_ring24.stl` | Ring 24 lens, 10.5 × 12.7 mm (oval) | 24 | Clear PETG |
| `DomeLightBase.stl` | Base | 1 | Black PETG |

### Dome

`dome.py` generates `LED_dome_61.stl`. All STL files are in millimeters.

- The LED array is 3.375" across, and each LED is 0.188" × 0.188". The LEDs are arranged as one in the center plus rings of 8, 12, 16 and 24, about 0.48", 0.81", 1.18" and 1.54" from the center.
- Each of the 61 tapered channels starts as a 0.204" square at its LED and widens to a round window on the surface, from about 0.37" across on the outer ring to 0.6" at the top. Walls between channels are at least 0.08" (2 mm) thick, which keeps each LED's light separate.
- A pocket on the underside (3.395" across, 0.134" deep) holds the board with the LEDs facing up.
- A small notch on the rim marks 0°. Line it up with an LED on the outer ring and every ring lines up with its channels.
- Print rim-down.

The ring measurements are listed at the top of `dome.py`, so you can adjust them if your board differs. A quick low-detail test print is a good way to check the fit.

### Lenses

Each lens is a small dome cap (5.1 mm tall) with a plug on the underside.

- **Cap:** the underside is curved to match the dome surface, giving a flush glue surface. Each cap overlaps its hole by about 0.9 mm all around, with a 0.4 mm gap between neighboring caps.
- **Plug:** goes 2.5 mm into the hole, with 0.15 mm clearance on every side for glue.
- **Ring 16 and ring 24 lenses** have slanted, tapered plugs that follow the angled channels, so each fits only one way. Insert them at an angle along the channel, with the long side of the oval facing down toward the rim.

**Printing the lenses**

- Print with the flat end of the plug on the bed and the dome facing up. No supports needed.
- For best clarity: print slightly hot and slow, 100% infill, and thick walls (or the whole part as solid wall).

**Gluing:** use a glue that dries clear and won't fog clear plastic, such as UV-cure resin or clear epoxy. Regular super glue (cyanoacrylate) can leave a white haze.

## Firmware

`main.py` runs on the Pico and drives the LED array on GP6 with 7 lighting effects. `original_main.py` is the first version of the same code, kept for reference.

## Development notes

This project was built with help from Claude:

- **Dome:** from a photo of the LED array and its measurements, Claude wrote `dome.py`, which produced `LED_dome_61.stl`. It fit the LED array perfectly on the first print.
- **Lenses:** Claude generated the five lens STLs, checking that all 61 seat flush, clear the channel walls and don't touch each other.
- **Firmware:** I wrote the original effects code (`original_main.py`); Claude optimized it into the current `main.py`, about 1/3 the size with the same functionality.
- **Base:** I designed `DomeLightBase.stl` myself, which took a couple of hours.

All the dome and lens STL files were created in under 15 minutes, a job that would have taken me hours and several test prints.

I found the built in neopixel driver was a bit lacking and the driver by Blaž Rolih to be better. The driver also uses code from Adafruit so credit where credit is due. I added the driver to this repo but for more information you can click here to get to [Blaž Rolih's Repo](https://github.com/blaz-r/pi_pico_neopixel)
