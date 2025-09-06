import os
from PIL import Image
from typing import Optional
from src.config import Settings


def ocr_to_text(img: Image.Image, settings: Settings) -> str:
    if settings.OCR_ENGINE.lower() == "tesseract":
        return _ocr_tesseract(img, settings)
    else:
        return _ocr_tesseract(img, settings)


def _ocr_tesseract(img: Image.Image, settings: Settings) -> str:
    import pytesseract

    if settings.TESSERACT_CMD and os.path.exists(settings.TESSERACT_CMD):
        pytesseract.pytesseract.tesseract_cmd = settings.TESSERACT_CMD
    
    try:
        text = pytesseract.image_to_string(img, lang="eng+chi_tra")
    except Exception:
        text = pytesseract.image_to_string(img)
    return text.strip()
