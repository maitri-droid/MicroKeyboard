import board
import digitalio
import usb_hid
import time

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

pins = [
    board.GP0, board.GP1, board.GP2,
    board.GP3, board.GP4, board.GP5,
    board.GP6, board.GP7, board.GP8
]

buttons = []

for pin in pins:
    btn = digitalio.DigitalInOut(pin)
    btn.direction = digitalio.Direction.INPUT
    btn.pull = digitalio.Pull.UP
    buttons.append(btn)

while True:
    for i, btn in enumerate(buttons):
        if not btn.value:

            # -------- 9 FUNCTIONS -------- #

            # 1. Copy
            if i == 0:
                kbd.send(Keycode.CONTROL, Keycode.C)

            # 2. Paste
            elif i == 1:
                kbd.send(Keycode.CONTROL, Keycode.V)

            # 3. Cut
            elif i == 2:
                kbd.send(Keycode.CONTROL, Keycode.X)

            # 4. Undo
            elif i == 3:
                kbd.send(Keycode.CONTROL, Keycode.Z)

            # 5. Switch Apps
            elif i == 4:
                kbd.send(Keycode.ALT, Keycode.TAB)

            # 6. Screenshot
            elif i == 5:
                kbd.send(Keycode.WINDOWS, Keycode.SHIFT, Keycode.S)

            # 7. Save
            elif i == 6:
                kbd.send(Keycode.CONTROL, Keycode.S)

            # 8. Open Chrome
            elif i == 7:
                kbd.send(Keycode.WINDOWS)
                time.sleep(0.3)
                layout.write("chrome")
                time.sleep(0.3)
                kbd.send(Keycode.ENTER)

            # 9. Type custom text
            elif i == 8:
                layout.write("Maitri Gosar | Electronics Engineer")

            # Debounce (IMPORTANT)
            time.sleep(0.3)
