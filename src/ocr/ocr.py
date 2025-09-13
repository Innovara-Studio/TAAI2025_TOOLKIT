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
        # 嘗試多種配置
        configs = [
            '--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz一二三四五六七八九十百千萬億零壹貳參肆伍陸柒捌玖拾佰仟萬億元角分厘毫微納皮飛阿托茲優普朗克常數光速真空磁導率真空電容率基本電荷電子質量質子質量中子質量原子質量單位阿伏伽德羅常數波爾茲曼常數普朗克常數里德伯常數精細結構常數',
            '--oem 3 --psm 6',
            '--oem 1 --psm 6',
            '--oem 3 --psm 3'
        ]
        
        for config in configs:
            try:
                # 先嘗試中英文混合
                text = pytesseract.image_to_string(img, lang="eng+chi_tra", config=config)
                if len(text.strip()) > 10:
                    return text.strip()
                
                # 如果結果太短，嘗試只用中文
                text = pytesseract.image_to_string(img, lang="chi_tra", config=config)
                if len(text.strip()) > 10:
                    return text.strip()
                    
            except Exception:
                continue
                
        # 最後嘗試基本設定
        text = pytesseract.image_to_string(img)
        return text.strip()
            
    except Exception as e:
        print(f"[WARNING] OCR 錯誤: {e}")
        return ""
