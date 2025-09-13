#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from src.utils.capture import capture_active_or_full
from src.ocr.ocr import ocr_to_text
from src.config import Settings

def main():
    print("🔍 OCR 中文識別分析")
    print("=" * 60)
    
    # 載入設定
    settings = Settings()
    print(f"✅ 設定載入成功")
    print(f"📁 Tesseract 路徑: {settings.TESSERACT_CMD}")
    
    try:
        # 截圖
        print("\n📸 正在截圖...")
        img = capture_active_or_full()
        print(f"✅ 截圖完成，圖片尺寸: {img.size}")
        
        # 保存截圖供檢查
        img.save("ocr_analysis_screenshot.png")
        print("💾 截圖已保存為 ocr_analysis_screenshot.png")
        
        # OCR 識別
        print("\n📝 正在進行 OCR 識別...")
        text = ocr_to_text(img, settings)
        
        print("\n" + "=" * 60)
        print("🔍 OCR 識別結果分析:")
        print("=" * 60)
        print(f"📊 總字元數: {len(text)}")
        print(f"📊 非空白字元數: {len(text.strip())}")
        print("\n📝 完整識別內容:")
        print("-" * 60)
        print(text)
        print("-" * 60)
        
        # 分析中文字符
        chinese_chars = []
        for char in text:
            if '\u4e00' <= char <= '\u9fff':  # 中文字符範圍
                chinese_chars.append(char)
        
        print(f"\n🈶 識別到的中文字符: {len(chinese_chars)} 個")
        if chinese_chars:
            print(f"🈶 中文字符內容: {''.join(chinese_chars)}")
        else:
            print("❌ 未識別到中文字符")
        
        # 分析英文單詞
        words = text.split()
        english_words = [w for w in words if w.isalpha() and w.isascii()]
        print(f"\n🔤 識別到的英文單詞: {len(english_words)} 個")
        if english_words:
            print(f"🔤 英文單詞: {' '.join(english_words[:10])}...")  # 只顯示前10個
        
        # 分析特殊字符
        special_chars = [c for c in text if not c.isalnum() and not c.isspace()]
        print(f"\n🔣 特殊字符: {len(special_chars)} 個")
        if special_chars:
            unique_special = list(set(special_chars))
            print(f"🔣 特殊字符種類: {''.join(unique_special[:20])}...")
        
        print("\n" + "=" * 60)
        print("✅ OCR 分析完成！")
        
    except Exception as e:
        print(f"❌ 錯誤: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
