#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.llm.client import generate_replies
from src.config import Settings

def main():
    print("=" * 60)
    print(" Teams 對話輔助器 - OCR 測試工具")
    print("=" * 60)
    
    # 載入設定
    try:
        settings = Settings()
        print(f" 設定載入成功")
        print(f"   API Key: {settings.OPENAI_API_KEY[:20]}...")
        print(f"   模型: {settings.OPENAI_MODEL}")
        print(f"   OCR 引擎: {settings.OCR_ENGINE}")
        print(f"   Tesseract 路徑: {settings.TESSERACT_CMD}")
    except Exception as e:
        print(f" 設定載入失敗: {e}")
        return
    
    print("\n" + "=" * 60)
    print(" 開始截圖測試...")
    print("請確保您想要測試的內容在螢幕上可見")
    print("按 Enter 鍵開始截圖...")
    input()
    
    try:
        # 截圖
        print("正在截圖...")
        img = capture_active_or_full()
        print(f" 截圖完成，圖片尺寸: {img.size}")
        
        # OCR 識別
        print("正在進行 OCR 識別...")
        text = ocr_to_text(img, settings)
        
        print("\n" + "=" * 60)
        print(" OCR 識別結果:")
        print("=" * 60)
        print(text)
        print("=" * 60)
        print(f"識別到 {len(text)} 個字元")
        
        if not text or len(text.strip()) < 5:
            print("  OCR 未識別到足夠的文字")
            print("請檢查：")
            print("1. 螢幕上是否有清晰的文字內容")
            print("2. Tesseract OCR 是否正確安裝")
            print("3. 文字是否過小或模糊")
            return
        
        # 測試 LLM
        print("\n" + "=" * 60)
        print(" 測試 LLM 建議生成...")
        print("=" * 60)
        
        suggestions = generate_replies(text, settings)
        print(f" 生成 {len(suggestions)} 個建議:")
        
        for i, suggestion in enumerate(suggestions, 1):
            tone = suggestion.get("tone", "未知")
            risk = suggestion.get("risk_level", "未知")
            reply = suggestion.get("reply", "")
            print(f"\n{i}. [{tone} / {risk}]")
            print(f"   {reply}")
        
        print("\n" + "=" * 60)
        print(" 測試完成！")
        print("=" * 60)
        
    except Exception as e:
        print(f" 測試過程中發生錯誤: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
