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
        # 嘗試多種語言組合
        config = '--oem 3 --psm 6'
        
        # 先嘗試中英文混合
        text = pytesseract.image_to_string(img, lang="eng+chi_tra", config=config)
        
        # 如果識別結果太短，嘗試只用英文
        if len(text.strip()) < 10:
            text = pytesseract.image_to_string(img, lang="eng", config=config)
        
        # 如果還是太短，嘗試只用中文
        if len(text.strip()) < 10:
            text = pytesseract.image_to_string(img, lang="chi_tra", config=config)
            
    except Exception as e:
        print(f"[WARNING] OCR 錯誤: {e}")
        # 回退到基本設定
        try:
            text = pytesseract.image_to_string(img)
        except Exception:
            text = ""
    
    return text.strip()
