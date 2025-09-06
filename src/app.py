import sys
import threading
from dotenv import load_dotenv
from src.utils.hotkey import HotkeyListener
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.llm.client import generate_replies
from src.ui.overlay import SuggestionOverlay
from src.config import Settings

load_dotenv()
settings = Settings()

overlay = None


def handle_trigger():
    print("[DEBUG] 熱鍵觸發！")
    try:
        # 擷取螢幕
        img = capture_active_or_full()
        print("[DEBUG] 螢幕擷取完成")
        
        # 使用 OCR 讀取文字
        text = ocr_to_text(img, settings)
        print(f"[DEBUG] OCR 文字: {text[:200]}...")
        
        # 如果 OCR 沒有讀到文字，使用測試文字
        if not text or len(text.strip()) < 5:
            print("[DEBUG] OCR 未讀到文字，使用測試文字")
            text = "測試文字：主管詢問專案進度如何？"
        
        # 生成建議
        suggestions = generate_replies(text, settings)
        print(f"[DEBUG] 生成 {len(suggestions)} 個建議")
        
        # 顯示浮層
        global overlay
        if overlay is None:
            overlay = SuggestionOverlay(settings)
        overlay.show_suggestions(suggestions)
        print("[DEBUG] 浮層顯示完成")
    except Exception as e:
        print(f"[ERROR] 處理錯誤: {e}")
        import traceback
        traceback.print_exc()


def main():
    print("Teams 對話輔助器啟動中...")
    print(f"API Key: {settings.OPENAI_API_KEY[:20]}...")
    print(f"模型: {settings.OPENAI_MODEL}")
    print(f"除錯模式: {settings.DEBUG_LOG}")
    print("按 PrintScreen 鍵觸發功能...")
    
    # 啟動熱鍵監聽於背景執行緒
    listener = HotkeyListener(settings.HOTKEY, handle_trigger)
    t = threading.Thread(target=listener.run, daemon=True)
    t.start()

    # 啟動空的 Qt 應用以顯示浮層
    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    # 建立一次 overlay（直到第一次收到建議再顯示）
    global overlay
    overlay = SuggestionOverlay(settings)
    print("程式已啟動，等待熱鍵觸發...")
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
