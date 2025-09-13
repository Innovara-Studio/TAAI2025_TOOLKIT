import keyboard


class HotkeyListener:
    def __init__(self, hotkey: str, callback):
        self.hotkey = hotkey
        self.callback = callback

    def run(self):
        keyboard.add_hotkey(self.hotkey, self.callback)
        keyboard.wait()
