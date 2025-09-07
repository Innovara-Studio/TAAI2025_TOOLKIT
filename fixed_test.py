#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.llm.client import generate_replies
from src.config import Settings

def main():
    print(" Teams 對話輔助器 - 修復版測試")
    print("=" * 50)
    
    # 載入設定
    settings = Settings()
    print(f" 設定載入成功")
    
    try:
        # 截圖
        print(" 正在截圖...")
        img = capture_active_or_full()
        print(f" 截圖完成，圖片尺寸: {img.size}")
        
        # OCR 識別
        print(" 正在進行 OCR 識別...")
        text = ocr_to_text(img, settings)
        
        print("\n" + "=" * 50)
        print("OCR 識別結果:")
        print("=" * 50)
        print(text)
        print("=" * 50)
        print(f"識別到 {len(text)} 個字元")
        
        # 如果 OCR 沒有讀到文字，使用測試文字
        if not text or len(text.strip()) < 5:
            print("  OCR 未讀到文字，使用測試文字")
            text = "測試文字：主管詢問專案進度如何？"
        
        # LLM 建議生成
        print("\n 正在生成 LLM 建議...")
        suggestions = generate_replies(text, settings)
        
        print("\n" + "=" * 50)
        print("LLM 建議結果:")
        print("=" * 50)
        
        for i, suggestion in enumerate(suggestions, 1):
            tone = suggestion.get("tone", "未知")
            risk = suggestion.get("risk_level", "未知")
            reply = suggestion.get("reply", "")
            print(f"\n{i}. [{tone} / {risk}]")
            print(f"   {reply}")
        
        print("\n" + "=" * 50)
        print(" 測試完成！")
        
        # 詢問是否要顯示浮層
        print("\n是否要顯示浮層 UI？(y/n): ", end="")
        choice = input().lower()
        if choice == 'y':
            show_overlay(suggestions, settings)
        
    except Exception as e:
        print(f" 錯誤: {e}")
        import traceback
        traceback.print_exc()

def show_overlay(suggestions, settings):
    try:
        from PySide6.QtWidgets import QApplication
        from src.ui.overlay import SuggestionOverlay
        
        app = QApplication(sys.argv)
        overlay = SuggestionOverlay(settings)
        overlay.show_suggestions(suggestions)
        print(" 浮層已顯示！")
        print("請點擊建議按鈕測試功能")
        sys.exit(app.exec())
    except Exception as e:
        print(f" 浮層顯示失敗: {e}")

if __name__ == "__main__":
    main()
