import time
import keyboard
import pyperclip


def copy_and_paste(text: str, auto_send: bool = False):
    pyperclip.copy(text)
    time.sleep(0.05)
    keyboard.press_and_release("ctrl+v")
    time.sleep(0.05)
    if auto_send:
        keyboard.press_and_release("enter")
