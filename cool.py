import keyboard
import time
while True:
    keyboard.block_key("windows")
    keyboard.block_key("alt")
    keyboard.block_key("ctrl")
    keyboard.block_key("shift")
    time.sleep(120)
    keyboard.unhook_all()
    time.sleep(1)