#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.llm.client import generate_replies
from src.config import Settings

def main():
    print(" 開始 OCR 識別和 LLM 建議生成...")
    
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
        
        if not text or len(text.strip()) < 5:
            print("  OCR 未識別到足夠的文字，使用測試文字")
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
        print(" 完成！")
        
    except Exception as e:
        print(f" 錯誤: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
