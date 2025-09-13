#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import time
from src.utils.capture import capture_active_or_full
from src.llm.client import generate_replies
from src.config import Settings

def main():
    print(" 快速測試版本 - 跳過 OCR")
    print("=" * 50)
    
    settings = Settings()
    print(f" 設定載入成功")
    
    # 使用固定的測試文字，跳過 OCR
    test_text = "主管：專案進度如何？預計什麼時候可以完成？"
    print(f" 使用測試文字: {test_text}")
    
    try:
        # 直接生成建議
        print("\n 正在生成 LLM 建議...")
        start_time = time.time()
        suggestions = generate_replies(test_text, settings)
        end_time = time.time()
        
        print(f"  生成時間: {end_time - start_time:.2f} 秒")
        
        print("\n" + "=" * 50)
        print(" LLM 建議結果:")
        print("=" * 50)
        print(f" 生成 {len(suggestions)} 個建議")
        
        for i, suggestion in enumerate(suggestions, 1):
            tone = suggestion.get("tone", "未知")
            risk = suggestion.get("risk_level", "未知")
            reply = suggestion.get("reply", "")
            print(f"\n{i}. [{tone} / {risk}]")
            print(f"   {reply}")
        
        print("\n" + "=" * 50)
        print(" 測試完成！")
        
        # 詢問是否要測試浮層
        print("\n是否要測試浮層顯示？(y/n): ", end="")
        choice = input().lower()
        if choice == 'y':
            test_overlay(suggestions, settings)
        
    except Exception as e:
        print(f" 錯誤: {e}")
        import traceback
        traceback.print_exc()

def test_overlay(suggestions, settings):
    try:
        from PySide6.QtWidgets import QApplication
        from src.ui.overlay import SuggestionOverlay
        
        print("\n  正在顯示浮層...")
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
