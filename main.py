from machine import Pin, SoftI2C, I2C
import time
from Libraries.pico_i2c_lcd import I2cLcd
from Libraries.veml7700 import VEML7700

# LEDs
red = Pin(18, Pin.OUT)
yellow = Pin(19, Pin.OUT)
green = Pin(20, Pin.OUT)

i2c1 = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)  # LCD Screen
i2c2 = SoftI2C(
    sda=Pin(26, pull=Pin.PULL_UP), scl=Pin(27, pull=Pin.PULL_UP), freq=100000
)  # Light Sensor

lcd = I2cLcd(i2c1, 0x27, 2, 16)
light_sensor = VEML7700(i2c=i2c2, it=100, gain=1 / 4)

# Each LCD box is made of 8 rows by 5 columns
ON = 0b11111
OFF = 0b00000

# Build rows into custom boxes (i.e., each of 16x2 boxes)
lcd.custom_char(0, bytearray([ON, ON, OFF, OFF, OFF, OFF, OFF, OFF]))
lcd.custom_char(1, bytearray([OFF, OFF, OFF, OFF, OFF, OFF, ON, ON]))
lcd.custom_char(2, bytearray([ON, ON, OFF, OFF, OFF, OFF, ON, ON]))

# Assign each custom box with a variable name
T = chr(0)  # Bar at the top
B = chr(1)  # Bar at the bottom
TB = chr(2)  # Bars at top + bottom
F = chr(255)  # Full box
_ = " "  # Empty box

# Each big number is 3 boxes wide: (top, bottom)
BIG_CHARACTERS = {
    "0": (F + T + F, F + B + F),
    "1": (T + F + _, B + F + B),
    "2": (TB + TB + F, F + B + B),
    "3": (TB + TB + F, B + B + F),
    "4": (F + B + F, _ + _ + F),
    "5": (F + TB + TB, B + B + F),
    "6": (F + TB + TB, F + B + F),
    "7": (T + T + F, _ + _ + F),
    "8": (F + TB + F, F + B + F),
    "9": (F + TB + F, B + B + F),
}


# Draws the big number
def draw_big_character(character, column):
    top, bottom = BIG_CHARACTERS[character]

    lcd.move_to(column, 0)
    lcd.putstr(top)

    lcd.move_to(column, 1)
    lcd.putstr(bottom)


def light_led(lux):
    if lux < 150:
        red.on()
        yellow.off()
        green.off()

    elif lux < 300:
        red.off()
        yellow.on()
        green.off()

    else:
        red.off()
        yellow.off()
        green.on()


def show_lux(lux):

    # Apply correction formula
    corrected_value = int(
        round(
            (((6.0135e-13 * lux - 9.3924e-9) * lux + 8.1488e-5) * lux + 1.0023) * lux, 0
        )
    )

    # Fit value into 3 digits
    scale = 1
    shrunk_value = corrected_value

    while shrunk_value > 999:
        shrunk_value = shrunk_value // 10
        scale = scale * 10

    lcd.clear()

    for i in range(len(str(shrunk_value))):
        draw_big_character(str(shrunk_value)[i], i * 4)

    if scale > 1:
        label = "x" + str(scale)  # E.g., "x10" or "x100"

        lcd.move_to(16 - len(label), 0)  # Right align
        lcd.putstr(label)

    lcd.move_to(13, 1)
    lcd.putstr("lux")

    light_led(corrected_value)


while True:
    show_lux(light_sensor.read_lux())

    time.sleep(1)
