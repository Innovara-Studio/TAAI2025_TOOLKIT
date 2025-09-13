#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.llm.client import generate_replies
from src.config import Settings

def test_ocr_step_by_step():
    print("=" * 60)
    print(" OCR 逐步測試工具")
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
        return False
    
    print("\n" + "=" * 60)
    print(" 步驟 1: 截圖測試")
    print("=" * 60)
    print("請確保螢幕上有清晰的文字內容")
    print("按 Enter 鍵開始截圖...")
    input()
    
    try:
        # 截圖
        print("正在截圖...")
        img = capture_active_or_full()
        print(f" 截圖完成，圖片尺寸: {img.size}")
        
        # 保存截圖供檢查
        img.save("test_screenshot.png")
        print(" 截圖已保存為 test_screenshot.png")
        
    except Exception as e:
        print(f" 截圖失敗: {e}")
        return False
    
    print("\n" + "=" * 60)
    print(" 步驟 2: OCR 識別測試")
    print("=" * 60)
    
    try:
        # OCR 識別
        print("正在進行 OCR 識別...")
        text = ocr_to_text(img, settings)
        
        print("OCR 原始結果:")
        print("-" * 40)
        print(repr(text))  # 使用 repr 顯示原始字串
        print("-" * 40)
        print("OCR 顯示結果:")
        print(text)
        print("-" * 40)
        print(f"識別到 {len(text)} 個字元")
        
        if not text or len(text.strip()) < 5:
            print("  OCR 未識別到足夠的文字")
            print("可能的原因：")
            print("1. 螢幕上沒有清晰的文字")
            print("2. 文字太小或模糊")
            print("3. Tesseract 語言包問題")
            print("4. 圖片品質問題")
            return False
        
        # 檢查是否為亂碼
        chinese_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
        english_chars = sum(1 for c in text if c.isalpha())
        total_chars = len([c for c in text if c.isalnum() or '\u4e00' <= c <= '\u9fff'])
        
        print(f"中文字符: {chinese_chars}")
        print(f"英文字符: {english_chars}")
        print(f"總有效字符: {total_chars}")
        
        if total_chars < 10:
            print("  識別到的有效字符太少，可能是亂碼")
            print("建議：")
            print("1. 確保螢幕上有大而清晰的文字")
            print("2. 嘗試放大瀏覽器或調整解析度")
            print("3. 檢查 Tesseract 安裝")
            return False
        
    except Exception as e:
        print(f" OCR 識別失敗: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n" + "=" * 60)
    print(" 步驟 3: LLM 測試")
    print("=" * 60)
    
    try:
        # 測試 LLM
        print("正在生成 LLM 建議...")
        suggestions = generate_replies(text, settings)
        print(f" 生成 {len(suggestions)} 個建議:")
        
        for i, suggestion in enumerate(suggestions, 1):
            tone = suggestion.get("tone", "未知")
            risk = suggestion.get("risk_level", "未知")
            reply = suggestion.get("reply", "")
            print(f"\n{i}. [{tone} / {risk}]")
            print(f"   {reply}")
        
    except Exception as e:
        print(f" LLM 測試失敗: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n" + "=" * 60)
    print(" 測試完成！")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = test_ocr_step_by_step()
    if success:
        print("\n 所有功能都正常運作！")
        print("現在您可以正常使用 Teams 對話輔助器了。")
    else:
        print("\n 測試失敗，請檢查上述建議。")
    
    input("\n按 Enter 鍵結束...")
