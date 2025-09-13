#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import time
import tkinter as tk
from tkinter import messagebox, simpledialog
from src.llm.client import generate_replies
from src.config import Settings

class TextSelector:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()  # 隱藏主視窗
        
    def get_text(self):
        """讓使用者輸入文字"""
        text = simpledialog.askstring(
            "Teams 對話輔助器", 
            "請輸入要分析的對話內容：",
            initialvalue="主管：專案進度如何？預計什麼時候可以完成？"
        )
        return text

def main():
    print(" 文字框選版本 - 直接輸入文字")
    print("=" * 50)
    
    settings = Settings()
    print(f" 設定載入成功")
    print(f" API Key: {settings.OPENAI_API_KEY[:20]}...")
    
    # 建立文字選擇器
    selector = TextSelector()
    
    try:
        # 讓使用者輸入文字
        print("\n 請在彈出的視窗中輸入要分析的對話內容...")
        test_text = selector.get_text()
        
        if not test_text:
            print(" 未輸入文字，程式結束")
            return
            
        print(f" 輸入的文字: {test_text}")
        
        # 生成建議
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
        print(" 建議生成完成！")
        
        # 詢問是否要顯示浮層
        print("\n是否要顯示浮層視窗？(y/n): ", end="")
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
        
        app = QApplication(sys.argv)
        overlay = SuggestionOverlay(settings)
        overlay.show_suggestions(suggestions)
        print(" 浮層已顯示！")
        print("請點擊建議按鈕測試功能")
        print("按 Ctrl+C 退出")
        
        try:
            app.exec()
        except KeyboardInterrupt:
            print("\n 程式結束")
            
    except Exception as e:
        print(f" 浮層顯示失敗: {e}")

if __name__ == "__main__":
    main()
