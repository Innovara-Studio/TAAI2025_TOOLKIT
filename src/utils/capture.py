from mss import mss
from PIL import Image


def capture_active_or_full():
    with mss() as sct:
        monitor = sct.monitors[1]
        img = sct.grab(monitor)
        pil = Image.frombytes("RGB", img.size, img.rgb)
        return pil
