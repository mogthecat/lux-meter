# lux-meter

A light meter that reads the light level from a VEML7700 sensor and shows it in large digits on a 16x2 LCD screen, with red, yellow and green LEDs showing how bright it is. Programmed in MicroPython on a Raspberry Pi Pico.

## How to run

1. Flash MicroPython onto the Pico.
2. Set the circuit up physically, making sure the right pins are correctly placed (see the pin layout below).
3. Copy `main.py` and the `Libraries` folder onto the Pico and restart it, e.g. with `mpremote`:
   ```
   mpremote cp -r main.py Libraries : + reset
   ```
4. `main.py` runs automatically on boot and updates the reading once every second.

> [!NOTE]
> The folder must be called `Libraries` (capital L) and sit next to `main.py`, because the code imports from `Libraries.pico_i2c_lcd`, `Libraries.lcd_api` and `Libraries.veml7700`.

### Files

| File | What it is |
| --- | --- |
| `main.py` | Everything that runs on the Pico: reads the sensor, draws the big digits and controls the LEDs |
| `Libraries/lcd_api.py` | Commands for HD44780 character LCDs (clear, move cursor, custom characters, etc.) |
| `Libraries/pico_i2c_lcd.py` | Sends those commands to the LCD through its PCF8574 I2C backpack |
| `Libraries/veml7700.py` | Driver for the VEML7700 light sensor |

### LEDs

| LED | Light level |
| --- | --- |
| Red | Below 150 lux |
| Yellow | 150 to 299 lux |
| Green | 300 lux or more |

## Equipment
- Raspberry Pi Pico
> [!NOTE]
> Any microcontroller with MicroPython support should be acceptable, but the pin numbers will need changing.
- 16x2 LCD screen with an I2C backpack (PCF8574)
> [!NOTE]
> The code expects the backpack at I2C address `0x27`. Some backpacks use `0x3F` instead. If the screen lights up but stays blank, change the address in `main.py`.
- Adafruit VEML7700 lux sensor
- Red, yellow and green LEDs, each with a resistor
- Breadboard and pin-to-pin wires

## Pin Layout

| LCD backpack | Pico |
| --- | --- |
| VCC | 5V rail (VBUS, physical pin 40) |
| GND | GND rail (physical pin 38) |
| SDA | GP0 (I2C0 SDA), physical pin 1 |
| SCL | GP1 (I2C0 SCL), physical pin 2 |

| VEML7700 | Pico |
| --- | --- |
| VIN | 5V rail |
| GND | GND rail |
| SDA | GP26, physical pin 31 |
| SCL | GP27, physical pin 32 |

| LED | Pico |
| --- | --- |
| Red | GP18, physical pin 24 |
| Yellow | GP19, physical pin 25 |
| Green | GP20, physical pin 26 |

Each LED goes from its GP pin, through a resistor, to the GND rail.

> [!NOTE]
> GP numbers are different to the physical pin numbers. The LCD and the light sensor are on separate I2C buses: the LCD uses the Pico's hardware I2C0, and the sensor uses software I2C on GP26 and GP27.

## How the big digits work

Each character box on the LCD is 5 pixels wide and 8 pixels tall. The code makes three custom characters: a bar at the top, a bar at the bottom, and bars at both. Together with a fully filled box and a blank space, these build each digit from a block 3 boxes wide and 2 boxes tall (both rows of the screen).

With a gap between digits, only 3 big digits fit next to the "lux" label. Readings above 999 are divided by 10 until they fit, and a label such as `x10` or `x100` appears in the top-right corner. For example, 1560 lux shows as `156` with `x10`.

The raw reading from the sensor goes through Vishay's correction formula for the VEML7700, which makes bright readings more accurate.

## Photographs

![Front view](images/front-view.jpg)
Picture 1: Front view of the project. The reading is above 300 lux, so the green LED is on.

![Top view showing x10](images/top-view-x10.jpg)
Picture 2: Top view in bright light. The screen shows `156` with `x10`, meaning about 1560 lux.

![Low light](images/low-light-red.jpg)
Picture 3: In low light the screen shows 77 lux and the red LED is on.

![Medium light](images/medium-light-yellow.jpg)
Picture 4: In medium light the screen shows 173 lux and the yellow LED is on.

## Credits

- `lcd_api.py` and `pico_i2c_lcd.py` are adapted from Dave Hylands' [python_lcd](https://github.com/dhylands/python_lcd) library (MIT).
- `veml7700.py` is by Joseph Hopfmüller, a fork of Christophe Rousseau's [veml7700](https://github.com/palouf34/veml7700) module (MIT). The licence is in the file.

## Footnote

> [!WARNING]
> This repository is not planned on being maintained. It is just a place to upload my code. If there are any questions regarding code, setup, etc, I am happy to answer them. Otherwise, there will be few changes to this repository.
