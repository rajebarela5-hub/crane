def on_button_pressed_a():
    pass
input.on_button_pressed(Button.A, on_button_pressed_a)
from microbit import *
import robot

while True:
    if button_a.is_pressed():
        robot.forward(50)
    elif button_b.is_pressed():
        robot.stop()
    sleep(100)