import os
from pydantic import BaseModel
from dotenv import load_dotenv

# 載入 .env 檔案
load_dotenv()


class Settings(BaseModel):
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_BASE_URL: str = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    AUTO_SEND: bool = os.getenv("AUTO_SEND", "false").lower() == "true"
    DEBUG_LOG: bool = os.getenv("DEBUG_LOG", "false").lower() == "true"

    OCR_ENGINE: str = os.getenv("OCR_ENGINE", "tesseract")
    TESSERACT_CMD: str = os.getenv("TESSERACT_CMD", r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe")

    HOTKEY: str = os.getenv("HOTKEY", "print_screen")
